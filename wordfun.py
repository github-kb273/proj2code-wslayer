from getguess import *
#from scorekeep import *
import os
from flask import Flask
from flask import redirect,url_for,render_template,jsonify
from flask import request
import requests
#
#----------------------------------------------------------------------------#
#Global main()
#----------------------------------------------------------------------------#
gdictGlobal=dict()
gdictGlobal["nGuessCount"]=int(0)  #init guess count
gdictGlobal["strHeader"]="Header<BR>"
gdictGlobal["strFooter"]="Footer<BR>"
gdictGlobal["strContent"]="Content<BR>"
gdictGlobal["strPOSTURL"]="http://127.0.0.1:5000/formpost"
listGuess=[]
gdictGlobal["listGuess"]=listGuess
listCheck=[]
gdictGlobal["listCheck"]=listCheck
listWords=[]
gdictGlobal["listWords"]=listWords
gdictGlobal["nWordCount"]=int(0)
gdictGlobal["strCount"]="Count<BR>"
gdictGlobal["strCategory"]="Category<BR>"
gdictGlobal["bDebug"]=bool(False)
#
app=Flask(__name__,
          template_folder="templates",
          static_folder="static")
#
#----------------------------------------------------------------------------#
#Function:  reset0()
#----------------------------------------------------------------------------#
@app.route("/reset0")
def reset0():
    os._exit(100)
#    strReturn = redirect("http://127.0.0.1")
#    raise RuntimeError("exit")
    return strReturn
#
#----------------------------------------------------------------------------#
#Function:  reset()
#----------------------------------------------------------------------------#
@app.route("/reset")
def reset():
#    strReturn = redirect(url_for("home"))
#    strReturn="exit"
    strReturn = redirect("http://127.0.0.1:5000/reset0")
#    strReturn = render_template("wingame.html")
#    os._exit(0)
#    raise RuntimeError("exit")
    return strReturn
#
#----------------------------------------------------------------------------#
#Function:  getguess()
#****make single render_template()****
#----------------------------------------------------------------------------#
@app.route("/getguess")
def getguess():
    print("getguess():Enter")
    strGuess=request.args.get("wordguess")  #Obtain user word guess
    strUsername=request.args.get("username") #Obtain user name
    strReturn = GETGUESS_getguess(gdictGlobal,strGuess,strUsername)
    return strReturn
#
#----------------------------------------------------------------------------#
#Function:  home()
#----------------------------------------------------------------------------#
@app.route("/")
def home():
    strReturn = GETGUESS_home(gdictGlobal)
    return strReturn
#
#----------------------------------------------------------------------------#
#Function:  formpost()
#----------------------------------------------------------------------------#
@app.route("/formpost",methods=["POST","GET"])
def formpost():
    print("formpost():Enter")
    if(request.method=="POST"):
        strGuess=request.form["wordguess"]
        strUsername=request.form["username"]
    else:
        strGuess=request.args.get("wordguess")
        strUsername=request.args.get["username"]
    GETGUESS_formpost(gdictGlobal,strGuess,strUsername)
    strReturn=redirect("/")
    return strReturn
#
#
#----------------------------------------------------------------------------#
#Function:  app.run()
#----------------------------------------------------------------------------#
if(__name__=="__main__"):
    print("app.run()")
#  Load word set from file
    fileWords=open("wordlist.txt","r")
    strFile=fileWords.read()
    lineFile=strFile.split()
    fileWords.close()
#
    listWords=gdictGlobal["listWords"]
    for strLine in lineFile:
        listWords.append(strLine)
#        print(f"Word:{strLine}")
#
    nSelect=0
    nCheck=len(listWords)
    if(nSelect<nCheck):
        gdictGlobal["nWordSelect"]=nSelect
    else:
        gdictGlobal["nWordSelect"]=0
#
    listWords=gdictGlobal["listWords"]
#
    nSelect=gdictGlobal["nWordSelect"]
    strTemp=listWords[nSelect]
    listSep=strTemp.split(",")
    strCategory=listSep[1]
    gdictGlobal["strCategory"]=listSep[1]  #Word category
    gdictGlobal["strLength"]=str(len(listSep[2]))  #Get length of guess word
    gdictGlobal["strWinWord"]=listSep[2]  #Word to guess
#    gdictGlobal["nGuessCount"]=int(0)
    strCount=str(gdictGlobal["nGuessCount"])  #guess count string
    strLength=gdictGlobal["strLength"]
#    strCategory=gdictGlobal["strCategory"]
    strCategory=f"<FONT SIZE=4>My word is a {strCategory} and has {strLength} letters.</FONT><BR>"
    strCount="<FONT SIZE=4>There has been "+strCount+" guesses.</FONT><BR>"
    gdictGlobal["strCount"]=strCount  #String message for guess count
    gdictGlobal["strCategory"]=strCategory  #String message for category output
    gdictGlobal["strUsername"]=""
    gdictGlobal["nLifeScore"]=0
#
#    try:
    app.run(debug=True,host='0.0.0.0')
#    except (RuntimeError):
#        if(msg=="exit"):
#            print("exit")
#        os._exit(0)

