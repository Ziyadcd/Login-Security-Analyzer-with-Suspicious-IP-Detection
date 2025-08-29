from datetime import datetime
import re
def Information(text):
    try:
      with open(text,"r") as File:
       F=File.readlines()
       return F
    except:
      print("Problem de File ",text)
      return None
    
def Store(table):
  try:
    with open("../Filetxt/Store.txt","w") as file:
     for l in table.values():
       file.write(l)
  except:
    print("Problem de File Store.txt")   

def SusP(table):
  try:
    with open("../Filetxt/Sus.txt","w") as file:
     for key,l in table.items():
       file.write(str(key)+":"+str(l)+"\n")
  except Exception as e:
    print("Problem de File SusTop.txt ",e)   
def Total(TS,TF,TT):
  test=1
  try:
    with open("../Filetxt/Total.txt","w") as file:
      file.write("Total Success :"+str(TS)+"\nTotal Failed :"+str(TF)+"\nTotal Sign in :"+str(TT))  
      with open("../Filetxt/Time.txt","r") as file2:
       lines = file2.readlines()
       line1 = lines[0]
       line11=(line1.split(","))[0]
       for l in lines:
        l2=(l.split(","))[0]
        if l2 != line11:
         test+=1
         line11=l2
       file.write("\nNumber of Ips Unique : "+str(test)) 
    
  except Exception as e:
    print("Problem T ",e)  

def TimeToSecond(string):
  try:
    string2=string.strip()
    dt = datetime.strptime(string2,"%Y-%m-%d %H:%M:%S")
    return int(dt.timestamp())
  except Exception as e:
    print(e) 
def enterSus(table,atmp):
   try:
     with open("../Filetxt/FinalSUS.txt","w") as file:
       for key1, value1 in table.items():
         for key2,value2 in atmp.items():
          if int(value1)>= 5 and key1 == key2:
           file.write(str(key1)+" : "+str(value1)+" last time is : "+value2)
   except Exception as e:
      print("Error on EnterSus ",e) 
def username(line):
  try:
   res=(line.split(" ")[5])
   return res
  except Exception as e:
    print('Username err ',e)   


def trieStore():
  try:
   file2=open("../Filetxt/Store2.txt","w")
   with open("../Filetxt/Store.txt","r") as file:
     lines=file.readlines()
     lines2 = sorted(lines,key=username)
     for l in lines2:
       file2.write(l)
     file2.close()  
  except Exception as e:
     print(e)    

       

          

 
    

    

