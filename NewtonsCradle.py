
############################
# VSFX-160
# Proj: P03
# Version: 5
# Quarter: FA23
# Nov 2nd 2023
# BY: Garlos Gonzalez de Cosio Alvarez
# Rookies: https://www.therookies.co/u/CarlosGCA
##############################

import maya.api.OpenMaya as om
import maya.cmds as cmd
import math
# CONSTANTS
PFX = "CGA_"
frameL = 7
frameW = 5
balls = 5
ballSize = 1
rR=2.5

# PARTICULARS
rSr = 0.3
height = rSr+rR
roundness = 32

if cmd.objExists(PFX+"*"):
    cmd.delete(PFX+"*")

def frame(): #making the frame 

    curr= cmd.polyTorus(n = PFX+"tempFrame_01", r=rR, sr=rSr, tw=0, sx=32, sy=10)[0] #start with a torus
    curr
    cmd.setAttr(curr+".rotateY" ,(360/roundness)/2)
    cmd.setAttr(curr+".rotateZ", 90)
    cmd.select( curr+".e[0:13]", curr+".e[31:45]", curr+".e[63:77]", curr+".e[95:109]", curr+".e[127:141]", curr+".e[159:173]", curr+".e[191:205]", curr+".e[223:237]", curr+".e[255:269]", curr+".e[287:301]", curr+".e[319:334]", curr+".e[351:366]", curr+".e[383:398]", curr+".e[415:430]", curr+".e[447:462]", curr+".e[479:494]", curr+".e[511:526]", curr+".e[543:558]", curr+".e[575:590]", curr+".e[607:622]", curr+".e[639]"
,r=True)
    cmd.move (  0, 0, -frameL, r=True) #stretch it out to make it loooong
    cmd.select (curr, r=True)
    cmd.move ( 0, 0, frameL/2, r=True) 
    cmd.xform(centerPivots = True)
    cmd.duplicate(f"{PFX}tempFrame_01", n=f"{PFX}tempFrame_02")
    cmd.move (frameW, 0, 0, r= True)
    cmd.group(f"{PFX}tempFrame_01", f"{PFX}tempFrame_02", n=f"{PFX}tempFullFrame")
    cmd.move (-frameW/2, 0, 0, r= True)
    cmd.select(f"{PFX}tempFullFrame")
    cmd.polyUnite(n= f"{PFX}FullFrame")
    cmd.polySoftEdge( a=180 )
    cmd.move(0, height/2, 0 ,r=True)

frame()

## get coordinates for the CENTER of the frame (used for rings)
BarXYZ=cmd.objectCenter(PFX+"FullFrame",gl=True)# bar coords


def ballSwing():
    #ball portion
    curr= cmd.polySphere(n=PFX+"cradleBall-01" ,r=ballSize*0.7 ,sx=20 ,sy=20)[0]
    curr

    cmd.select (curr+".f[340:359]",curr+".f[384]", curr+".f[383]", curr+".f[382]", curr+".f[381]", curr+".f[380]", curr+".f[399]", curr+".f[398]", curr+".f[397]", curr+".f[396]", curr+".f[395]", curr+".f[394]", curr+".f[393]", curr+".f[392]", curr+".f[391]", curr+".f[390]", curr+".f[389]", curr+".f[388]", curr+".f[387]", curr+".f[386]", curr+".f[385]",r=True)
    cmd.move( 0, 0.15*ballSize, 0, r=True)              #add the little nub at the top by selecting and moving
    cmd.select( curr+".f[338]", curr+".f[339]", curr+".f[329]", curr+".f[328]",r=True)
    cmd.select (curr+".e[320:339]")
    cmd.polySoftEdge(a=0)  #give it some hard edges so it stands out more
    cmd.select (curr+".vtx[380]")
    base = cmd.xform(q=True ,ws=True, t=True)
    cmd.select (curr)
    cmd.xform(piv = base, ws = True)
    cmd.move(base[0]*-1,base[1]*-1+(rSr*2),base[2]*-1)

    #ring portion
    currR= cmd.polyTorus(n = PFX+"leftRing_01",ax = (0, 0 ,1) , r=rSr, sr=rSr/2.5, tw=0, sx=16, sy=10 )[0]
    currR 
    
    cmd.move(BarXYZ[0]-(frameW/2), BarXYZ[1]+rR, BarXYZ[2], a=True) #moving to desired location
    cmd.duplicate(f"{PFX}leftRing_01", n=f"{PFX}rightRing_01")
    cmd.move(BarXYZ[0]+(frameW/2), BarXYZ[1]+rR, BarXYZ[2], a=True)
    cmd.group(f"{PFX}leftRing_01", f"{PFX}rightRing_01", n=f"{PFX}tempRings_01")
    cmd.polyUnite(n= f"{PFX}rings_01")   #unite both rings for neeatness
    cmd.polySoftEdge( PFX+"rings_01",a=180 )

    # strings 
    angleBar=(BarXYZ[0]+(frameW/2), BarXYZ[1]+(rR), BarXYZ[2])
    pinpointR = cmd.xform(f"{PFX}cradleBall_01.vtx[381]",q=True ,ws=True, t=True)

    crd1, crd2 =(angleBar),(pinpointR)
    loc1, loc2 = om.MVector(crd1), om.MVector(crd2) #vector equation
    # print(om.MVector(loc2-loc1).length())
    ropeScale = om.MVector(loc2-loc1).length()   #hypotenuse of rope though vectors
    angleStringR = math.degrees(math.asin(((angleBar[0]-(.15*ballSize/ballSize))-(pinpointR[0]))/ropeScale)) #determine rope angle

    currCyl= cmd.polyCylinder(n=PFX+"cradleStrings_01",r=1, h=1, sx=16, sy=1, sz=1)[0]          #make the string
    currCyl
    cmd.select(currCyl,r=True)
    cmd.select (currCyl+".vtx[32]",r=True)
    base1 = cmd.xform(q=True ,ws=True, t=True) #align pivot with base of rope
    cmd.select(currCyl,r=True)
    cmd.xform(piv = base1, ws = True)
    cmd.move(pinpointR[0]+.15*ballSize,pinpointR[1]-.15*ballSize+.5,0) #align rope to end of ball
    cmd.rotate( 0,0,-angleStringR)
    cmd.scale(.05,ropeScale,.05) #scale rope to size 
    cmd.move(0,rSr*1.4,0, currCyl+".scalePivot",currCyl+".rotatePivot",os=True)
    
    cmd.polyMirrorFace( currCyl, direction=0, mergeMode=1 )         #Mirror the string
    
    # cmd.spaceLocator( p=(0,stringPivot[1],0),n="pivotRef" ) 
    # cmd.select('locator1',r=1)
    # cmd.move(-angleBar[0],angleBar[1],angleBar[2], ws=1)
    # cmd.select('locator2',r=1)
    # cmd.move(pinpointR[0]+.15*ballSize,pinpointR[1]-.15*ballSize,pinpointR[2], ws=1)
    stringPivot= (cmd.xform(f"{PFX}cradleStrings_01.scalePivot",f"{PFX}cradleStrings_01.rotatePivot", q=True, ws=True, t=True)) #get the pivot for the swings
    
    print("stringpivot1",stringPivot[1])
    cmd.group(f"{PFX}cradleStrings_01", f"{PFX}cradleBall_01", n=f"{PFX}swing_01")[0]

    cmd.move(0,stringPivot[1],0, f"{PFX}swing_01.scalePivot",f"{PFX}swing_01.rotatePivot",ws=True) #set the new pivot point for the swings


def SorB():             #this gives the balls more space if theyre big when compared to small
    if ballSize > 1:
        return (((frameL)-((ballSize*0.7)*2+(ballSize/2))))
    else:
        return (((frameL)-((ballSize*0.7)*2))/ballSize)

frameball = SorB()

if balls == 1: #only have 1 if theree is only one
    ballSwing()
else:
    if ((frameball)/balls) < 1:
        print("too many balls!, reduce the number or size of the balls because they wont fit!") #if the swings dont fit the frame, it won't let you place them
    else:
        ballSwing()
        for ball in range(balls): #duplication loop for the swings
            cmd.move(0,0,(((ballSize*0.7)*2)*(ball+.5))+(-((ballSize*0.7))*balls))
            cmd.duplicate(f"{PFX}swing_"+str("{:02d}".format(ball+1)))

        for ball in range(balls): #duplication loop for the rings
            cmd.select(f"{PFX}rings_"+str("{:02d}".format(ball+1)))
            cmd.move(0,0,(((ballSize*0.7)*2)*(ball+.5))+(-((ballSize*0.7))*balls))
            cmd.duplicate(f"{PFX}rings_"+str("{:02d}".format(ball+1)))
            
        cmd.delete(f"{PFX}swing_"+str("{:02d}".format(balls+1))) #delete the excess duplications 
        cmd.delete(f"{PFX}rings_"+str("{:02d}".format(balls+1)))
        # cmd.move((0,0,+(-((ballSize*0.7)*2)*balls)/2) )
        # cmd.select(PFX+"swing_*",PFX+"rings_*")

        #animation parts
        cmd.expression(object = f"{PFX}swing_01", s = f"{PFX}swing_01.rotateX = clamp(0,40,sin(time*3.5)*40)")
        cmd.expression(object = f"{PFX}swing_"+str("{:02d}".format(balls)), s = PFX+'swing_'+str("{:02d}".format(balls))+'.rotateX = clamp(-40,0,sin(time*3.5)*40)')


    #base for general presentation
cmd.polyCylinder(h=2,r=20,n=PFX+"base")
cmd.select(f"{PFX}base")
cmd.move(0,-1,0)

#shaders that i didnt get to do quite right
# ## 05: Arnold Standard Shader
# chrome = cmd.shadingNode ("aiStandardSurface", n = f"{PFX}chromeShd", asShader = True)
# cmd.select (f"{PFX}FullFrame")
# cmd.hyperShade (assign = chrome)
# cmd.setAttr (chrome + ".metalness", 1)
# cmd.setAttr (chrome + ".specularRoughness", .11)
# cmd.setAttr (chrome + ".baseColor", 1, 1, 1)

# steel = cmd.shadingNode ("aiStandardSurface", n = f"{PFX}steelShd", asShader = True)
# cmd.select (f"{PFX}cradleBall*")
# cmd.hyperShade (assign = steel)
# cmd.setAttr (steel + ".metalness", 1)
# cmd.setAttr (steel + ".specularRoughness", .15)
# cmd.setAttr (steel + ".baseColor", .5, .5, .5)

# string = cmd.shadingNode ("aiStandardSurface", n = f"{PFX}stringShd", asShader = True)
# cmd.select (f"{PFX}rings*",f"{PFX}cradleStrings*")
# cmd.hyperShade (assign = string)
# cmd.setAttr (string + ".metalness", 1)
# cmd.setAttr (string + ".specularRoughness", .15)
# cmd.setAttr (string + ".baseColor", .5, .5, .5)


# xmin,ymin,zmin,xmax,ymax,zmax=cmd.xform(bb=1, q=1 )
# avgX = (xmin+xmax)/2
# avgY = (ymin+ymax)/2
# avgZ = (zmin+zmax)/2

# print (avgX, avgY, avgZ)
