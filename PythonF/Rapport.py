from datetime import datetime
date = datetime.now()
date2=date.strftime("%Y-%m-%d %H:%M:%S")
try:
 total=open("../Filetxt/Total.txt","r")
 Sus =open("../Filetxt/FinalSUS.txt","r")
 user = open("../Filetxt/Store3.txt","r")
 user1 = user.readlines()
 SMS = open("../Filetxt/Sus.txt","r")
 ZZ= 0
 GG = SMS.readline().split(":")
 
 with open("../Filetxt/Rapport.txt","w") as file:
     file.write("================= SECURITY LOG ANALYZER REPORT =================\n\n")
     file.write("Report generated: "+date2+"\n\n")
     file.write("[1] General Statistics\n-------------------------------------------------\n")
     
     for l in total.readlines():
        file.write(l)
     file.write("\n-----------------------------------------------------------------\n")

     file.write("[ TOP SUSPICIOUS IP ] \n") 
     file.write(GG[0]+" Failed "+GG[1].strip("\n")+" Time\n")
     file.write("\n--------------------------------------------\n")
     file.write("[ Possible Targeted Account] \n") 
     p=int(user1[0].split(" ")[1])
     firstl = len(user1[0].split(" "))
     over= user1[0].split(" ")[0]
     for US in user1:
       p2 = int(US.split(" ")[1])
       if p < p2 and len(US.split(" ")) > 3:
        p = p2
        over = US.split(" ")[0]
        firstl = len(US.split(" "))
     if p > 5 and firstl > 3:
      file.write(over+" Possible targeted by brute-force due to multiple failed attempts from different IPs\n")
      file.write("-----------------------------------------------------------------\n")
     file.write("\n\n[2] Suspicious IPs (More than 5 fails in same moment)\n-------------------------------------------------\n")
     
     for l in Sus.readlines():
        file.write("-IP : "+str((l.split(" "))[0])+" :\n")
        file.write("   Failed Attempts: "+str((l.split(" "))[2])+"\n")
        file.write("   Last Attempt : "+str((l.split(" "))[7])+" "+str((l.split(" "))[8]))
        file.write("   Status: SUSPECTED BRUTE FORCE\n")
     file.write("\n[3] Per-User Login Summary\n")
     file.write("-------------------------------------------------\n")
     for l in user1:
       aler=False
       file.write("-User : "+(l.split(" "))[0]+"\n")
       file.write("Total failed : "+(l.split(" "))[1]+"\n")
       test22 = (l.split(" "))[2]
       file.write("Ip involved : ")
       for l2 in l.split(" "):
         if l2 == test22 or aler==True :
           file.write(l2.strip("\n")+",")
           aler=True
       file.write("\n\n")    
     file.write("\n\nEND OF RAPPORT") 
    
except Exception as e:
 print("Error de rapport ",e)
