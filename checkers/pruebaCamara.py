import cv2
import numpy as np
import math
import operator
import time
import urllib.request

from rectaInterseccion import *
from checkers import Piece
from checkers import Board

tamano_imagen=500

def four_point_transform(image, pts):
    # obtain a consistent order of the points and unpack them
    # individually
    rect = order_points(pts)
    (tl, tr, br, bl) = rect

    # compute the width of the new image, which will be the
    # maximum distance between bottom-right and bottom-left
    # x-coordiates or the top-right and top-left x-coordinates
    widthA = np.sqrt(((br[0] - bl[0]) ** 2) + ((br[1] - bl[1]) ** 2))
    widthB = np.sqrt(((tr[0] - tl[0]) ** 2) + ((tr[1] - tl[1]) ** 2))
    maxWidth = max(int(widthA), int(widthB))

    # compute the height of the new image, which will be the
    # maximum distance between the top-right and bottom-right
    # y-coordinates or the top-left and bottom-left y-coordinates
    heightA = np.sqrt(((tr[0] - br[0]) ** 2) + ((tr[1] - br[1]) ** 2))
    heightB = np.sqrt(((tl[0] - bl[0]) ** 2) + ((tl[1] - bl[1]) ** 2))
    maxHeight = max(int(heightA), int(heightB))

    # now that we have the dimensions of the new image, construct
    # the set of destination points to obtain a "birds eye view",
    # (i.e. top-down view) of the image, again specifying points
    # in the top-left, top-right, bottom-right, and bottom-left
    # order
    '''
    dst = np.array([
            [0, 0],
            [maxWidth - 1, 0],
            [maxWidth - 1, maxHeight - 1],
            [0, maxHeight - 1]], dtype = "float32")'''

    dst = np.array([
            [0, 0],
            [tamano_imagen, 0],
            [tamano_imagen, tamano_imagen],
            [0, tamano_imagen]], dtype = "float32")
    # compute the perspective transform matrix and then apply it
    M = cv2.getPerspectiveTransform(rect, dst)
    warped = cv2.warpPerspective(image, M, (tamano_imagen, tamano_imagen))
    '''warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))'''

    # return the warped image
    return warped

def order_points(pts):

    # initialzie a list of coordinates that will be ordered
    # such that the first entry in the list is the top-left,
    # the second entry is the top-right, the third is the
    # bottom-right, and the fourth is the bottom-left
    rect = np.zeros((4, 2), dtype = "float32")

    # the top-left point will have the smallest sum, whereas
    # the bottom-right point will have the largest sum
    s = pts.sum(axis = 1)
    rect[0] = pts[np.argmin(s)]
    rect[2] = pts[np.argmax(s)]

    # now, compute the difference between the points, the
    # top-right point will have the smallest difference,
    # whereas the bottom-left will have the largest difference
    diff = np.diff(pts, axis = 1)
    rect[1] = pts[np.argmin(diff)]
    rect[3] = pts[np.argmax(diff)]

    # return the ordered coordinates
    return rect


def leerTablero(ip):
    #rojo
    rojo_bajos1 = np.array([int(330/2),int(40*255/100),int(20*255/100)])
    rojo_altos1 = np.array([int(360/2),int(100*255/100),int(100*255/100)])
    rojo_bajos2 = np.array([int(0/2),int(40*255/100),int(20*255/100)])
    rojo_altos2 = np.array([int(20/2),int(100*255/100),int(100*255/100)])
    #verde
    verde_bajo=np.array([int(75/2),int(20*255/100),int(20*255/100)])
    verde_alto=np.array([int(150/2),int(100*255/100),int(100*255/100)])


    elapsed_time=1
    ##img = cv2.VideoCapture('http://192.168.1.141:8080/video')
    url='http://'+ip+'/photoaf.jpg'
    # Use urllib to get the image from the IP camera
    imgResponse = urllib.request.urlopen(url,timeout=20)
    # Numpy to convert into a array
    imgNp = np.array(bytearray(imgResponse.read()),dtype=np.uint8)
    # Decode the array to OpenCV usable format
    img = cv2.imdecode(imgNp,-1)

        
    ##ret, img = cap.read()
    start_time = time.time()
    ##img = cv2.imread('img2.jpg')
    ##img = cv2.resize(img,None,fx=0.2, fy=0.2, interpolation = cv2.INTER_CUBIC)
    ##img = cv2.fastNlMeansDenoisingColored(img,None,10,10,7,21)
    kernel = np.ones((5,5),np.float32)/25
    img = cv2.filter2D(img,-1,kernel)

    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray,50,150,apertureSize = 3, L2gradient=True)

    ##cv2.imshow("bordes", img)

    lines = cv2.HoughLines(edges,1,np.pi/6,50)
    if (lines is not None):
        lines = lines[:,0]
        ##ordenar lista de rectas
        ind = np.lexsort((lines[:,0],lines[:,1]))
        lines = lines[ind]
        _,cambio = lines[0]
        cant=0;
        rectas = []

        for i in range (0,len(lines)):
            ##obtener solo las rectas mas cercanas a los bordes del tablero
            if(cambio != lines[i][1] or i ==0 or i+1==len(lines)or cambio != lines[i+1][1]):
                cant+=1
                cambio = lines[i][1]
                rho,theta = lines[i]
                a = math.cos(theta)
                b = math.sin(theta)
                x0 = a * rho
                y0 = b * rho
                pt1 = (int(x0 + 1000*(-b)), int(y0 + 1000*(a)))
                pt2 = (int(x0 - 1000*(-b)), int(y0 - 1000*(a)))    

                rectas.append(pt1)
                rectas.append(pt2)
                
                cv2.line(img, pt1, pt2, (0,0,255), 3, cv2.LINE_AA)
                if(cant==4):
                    break
        if(len(rectas)==8):
            L1 =linea(punto(rectas[0][0],rectas[0][1]),punto(rectas[1][0],rectas[1][1]))
            L2 =linea(punto(rectas[2][0],rectas[2][1]),punto(rectas[3][0],rectas[3][1]))
            L3 =linea(punto(rectas[4][0],rectas[4][1]),punto(rectas[5][0],rectas[5][1]))
            L4 =linea(punto(rectas[6][0],rectas[6][1]),punto(rectas[7][0],rectas[7][1]))

            intersecciones=np.vstack((L1.intersecta(L3), L1.intersecta(L4),L2.intersecta(L3),L2.intersecta(L4)))
            imagenNueva = four_point_transform(img,intersecciones)

            
    ####################################################################
    ###############        CIRCULOS   VERDE         ####################
    ####################################################################
            
        ##FILTRO COLOR VERDE
        hsv = cv2.cvtColor(imagenNueva, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, verde_bajo, verde_alto)
        ##kernel = np.ones((3,3),np.uint8)
        ##transformacion = cv2.morphologyEx(mask,cv2.MORPH_CLOSE,kernel)
        res = cv2.bitwise_and(imagenNueva,imagenNueva, mask= mask)
        gray_verde = cv2.cvtColor(res, cv2.COLOR_BGR2GRAY)
        edges_verde = cv2.Canny(gray_verde, 50, 150, apertureSize = 3)
        ##cv2.imshow('res verde',edges_verde)
        
        circles = cv2.HoughCircles(edges_verde,cv2.HOUGH_GRADIENT,1,20, param1=30,param2=15,minRadius=20,maxRadius=30)
        ncir = 0
        pos_circulos_verdes=[]
        if circles is not None:
            circles = np.uint16(np.around(circles))
            for i in circles[0,:]:
                # dibujamos el circulo externo
                cv2.circle(imagenNueva,(i[0],i[1]),i[2],(255,0,0),3)
                ##guardar lista de puntos verdes
                pos_circulos_verdes.append((i[0],i[1]))
                # dubujamos el centro del circulo
                #cv2.circle(imagenNueva,(i[0],i[1]),2,(0,0,255),3)

                ncir += 1 # incrementamos el contador de circulos

        print("Circulos verdes encontrados:",ncir)

    ####################################################################
    ###############        CIRCULOS   ROJO          ####################
    ####################################################################        
        
        ##FILTRO COLOR ROJO
        hsv = cv2.cvtColor(imagenNueva, cv2.COLOR_BGR2HSV)
        mascara_rojo1 = cv2.inRange(hsv, rojo_bajos1, rojo_altos1)
        mascara_rojo2 = cv2.inRange(hsv, rojo_bajos2, rojo_altos2)
        mask = cv2.add(mascara_rojo1, mascara_rojo2)
        ##cv2.imshow('res rojo',mask)
        ##kernel = np.ones((3,3),np.uint8)
        ##transformacion = cv2.morphologyEx(mask,cv2.MORPH_CLOSE,kernel)
        res = cv2.bitwise_and(imagenNueva,imagenNueva, mask= mask)
        gray_rojo= cv2.cvtColor(res, cv2.COLOR_BGR2GRAY)
        edges_rojo = cv2.Canny(gray_rojo, 50, 150, apertureSize = 3)
        ##cv2.imshow('res rojo',edges_rojo)
        
        circles = cv2.HoughCircles(edges_rojo,cv2.HOUGH_GRADIENT,1,20, param1=20,param2=15,minRadius=20,maxRadius=30)
        ncir = 0
        pos_circulos_rojos=[]
        if circles is not None:
            circles = np.uint16(np.around(circles))
            for i in circles[0,:]:
                # dibujamos el circulo externo
                cv2.circle(imagenNueva,(i[0],i[1]),i[2],(255,0,0),3)
                pos_circulos_rojos.append((i[0],i[1]))
                # dubujamos el centro del circulo
                cv2.circle(imagenNueva,(i[0],i[1]),2,(0,0,255),3)

                ncir += 1 # incrementamos el contador de circulos

        print("Circulos rojos encontrados:",ncir)
        ##cv2.imshow("imagen recortada", imagenNueva)
        ##cv2.imshow("Circulos y lineas", img)

    ####################################################################
    ####################################################################
        



    ROJOS= []
    VERDES=[]
    ## tamano del tablero
    tam_tablero=8
    tam= tamano_imagen/tam_tablero
    img_board = Board(tam_tablero)
    ##ROJO EQUIVALENTE A FICHAS BLANCAS
    for i in range(len(pos_circulos_rojos)):
        x=pos_circulos_rojos[i][0]
        y=pos_circulos_rojos[i][1]
        posX = math.ceil(x/tam)-1
        posY = math.ceil(y/tam)-1
        ROJOS.append((posY,posX))
        img_board.place(posY, posX, Piece('blanco'))

    ##VERDE EQUIVALENTE A FICHAS NEGRAS
    for i in range(len(pos_circulos_verdes)):
        x=pos_circulos_verdes[i][0]
        y=pos_circulos_verdes[i][1]
        posX = math.ceil(x/tam)-1
        posY = math.ceil(y/tam)-1
        VERDES.append((posY,posX))
        img_board.place(posY, posX, Piece())


    print(pos_circulos_rojos)
    print(ROJOS)
    print(pos_circulos_verdes)
    print(VERDES)

    ##img_board.display()




    elapsed_time = time.time() - start_time
    print(elapsed_time)
    ##cv2.waitKey(0)
    return(img_board,imagenNueva)
    
##leerTablero('192.168.43.102:8080')   

                
        

# When everything done, release the capture

##cv2.destroyAllWindows()
