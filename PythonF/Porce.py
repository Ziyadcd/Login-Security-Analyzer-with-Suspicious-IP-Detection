from Info import Information
from Info import Store
from Info import SusP
from collections import defaultdict
from Info import Total
from Info import TimeToSecond
from Info import enterSus
from Info import trieStore
import re
import ipaddress
table2 = {}
table2 = defaultdict(lambda : False)
table222 = defaultdict(lambda : False)

attempts ={}
atmp ={}
def trie():
 try:
    with open("../Filetxt/Time.txt","w") as file:
     for l in F:
       match = pat.search(l) 
       if match :
        file.write(match.group(1)+","+match.group(3)+"\n")
 except Exception as a:
    print("Problem de trie ",a)
def trie2():
  try:
    with open("../Filetxt/Time.txt","r")as file:
      PF = file.readlines()
      entries = list(map(str.strip,PF))
      entries.sort(key=lambda x :ipaddress.ip_address(x.split(",")[0]))
      with open("../Filetxt/fff.txt","w") as file2:
       for kj in entries:
        file2.write(kj+"\n")
  except Exception as e :
    print('problem de trie 2')      
def CalSusT():
   try:
    file2 = open("../Filetxt/Timerem.txt","w")
    COUNT =0
    tablet ={}
    kj=0
    with open("../Filetxt/fff.txt","r") as file:
      lines = file.readlines()
      
     
      for l in lines:
        test=(l.split(','))[0]
        test2 = TimeToSecond(((l.split(','))[1]).strip())

       

        for l4 in lines:
          l2=(l4.split(","))[0]
          l3 = TimeToSecond((l4.split(","))[1])
          if l2 == test and abs(int(l3)-int(test2)) <= 2 :
           COUNT+=1
          if l2 != test:
            continue 
        
        if table2[str(test)+" "+str(test2)] == False and table2[str(test)+" "+str(test2 + 1)] == False and table2[str(test)+" "+str(test2 + 2)]==False and table2[str(test)+" "+str(test2 - 1)]==False and table2[str(test)+" "+str(test2 - 2)]==False:
         file2.write(str(test)+" logged "+str(COUNT)+" in same moment last time : "+str((l.split(','))[1].strip())+"\n")
         table2[str(test)+" "+str(test2)] = True
          
        COUNT=0 
         
         
      
        table2[str(test)+" "+str(test2)] = True
       
        
           
      file2.close()
   except Exception as s:
      print("Problem de CalSysT ",s)  
def CouUs():
  file2 = open("../Filetxt/Store3.txt","w")
  with open("../Filetxt/Store2.txt","r") as file:
    i=0
    lines=file.readlines()
  
    for i,l in enumerate(lines):
     test = (l.split(" "))[5]
     nom0 = int((l.split(" "))[7])
     up = (l.split(" "))[0]
     for j,l2 in enumerate(lines):
       test2 = (l2.split(" "))[5]
       nom02 = int((l2.split(" "))[7])
       if test2 != test :
        continue
       if test2 == test and j != i:
         nom0=nom02+nom0
         up = up+" "+(l2.split(" "))[0]
     if table222[test] == False:
       file2.write(str(test)+" "+str(nom0)+" "+up+"\n")
       table222[test]=True       



     
def MaxATT():
  try:
    with open("../Filetxt/Timerem.txt","r") as file:
      lines = file.readlines()
      for line in lines:
        attp=(line.split(" "))[2]
        tmp=(line.split(" "))[9]+" "+(line.split(" "))[10]
        ip=(line.split(" "))[0]
        if ip not in attempts or attp > attempts[ip]:
          attempts[ip]=attp
          atmp[ip]=tmp  
  except Exception as e:
    print(e," Problem de maxatt")      

sec= 0
ins=0
fe=0
pat = re.compile(r"Ip (\d+\.\d+\.\d+\.\d+) tried to log into (\w+) at (\d+-\d+-\d+ \d+:\d+:\d+) (\w+)")
table={}
Sort={}
ivb=0
Co=0
TS=0
TF=0
TT=0
Rick = defaultdict(lambda : False)
F = Information(r"C:\\xampp\htdocs\SiteW\PhpFiles\Write.txt")
for f2 in F:
    match = pat.search(f2)
    if match:
      TT+=1
      test=match.group(1)
      test2=match.group(2)
      if match.group(4)== "Failed":
       TF+=1
      if match.group(4)== "successfully":
       TS+=1
      if Rick[test+" "+test2] == False:
         sec=0
         fe=0
         for f3 in F:
           match2 = pat.search(f3) 
        
           if match2  and match2.group(1)==test and match2.group(2)==test2:
            if match2.group(4) == "successfully":
             sec+=1
            if match2.group(4) == "Failed":
             fe+=1
            Date=match2.group(3)
         if sec>0:
           table[ins]=" Logged into "+test2+" Successfully "+str(sec)+" Times last seen : "+Date+"\n"
           ins+=1
         if fe>0:
            table[ins]=test+" Tried to log into "+test2+" Failled "+str(fe)+" Times last seen : "+Date+"\n"
            ins+=1
         Rick[test+" "+test2]=True
         Store(table)
IPF =defaultdict(lambda:False)
for f in F:
  match3 = pat.search(f)
  if match3:
    test = match3.group(1)
    test2=match3.group(4)
    if IPF[test+" "+test2] == False and test2 == "Failed":
      Co=0
      for f2 in F:
       match4 =  pat.search(f2)
       if match4 and match4.group(1) == test and match4.group(4) == test2 :
         Sort[test]=Co+1
         Co+=1
      IPF[test+" "+test2]=True
      ivb+=1   
p= dict(sorted(Sort.items(),key=lambda item: item[1] ,reverse=True))
SusP(p)
Total(TS,TF,TT)
trie()
trie2()
CalSusT()
MaxATT()
enterSus(attempts,atmp)
trieStore()     
CouUs()





  
print