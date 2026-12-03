import re
t=open("../vo_lines.txt",encoding="utf-8").read()
R={"Otrar":"Otrahr","Temujin":"Temoojin","Yesugei":"Yesoo-guy","Toghrul":"Toh-grool","Jamukha":"Jamooka","Khwarazmian":"Kwarazmian","Inalchuq":"Inal-chook","Kyzylkum":"Kizzle-koom","Nishapur":"Nisha-poor","Subutai":"Sooboo-tie","Jebe":"Jebbeh","Hulagu":"Hoolagoo","Zhongdu":"Jong-doo","Xia":"Shyah","Qutuz":"Kootooz","Ain Jalut":"Ine Jaloot","Ibn al-Athir":"Ibbin al Atheer","Cambyuskan":"Cambyoos-kahn","HOA":"H.O.A.","Baljuna":"Bal-joona","Mamluks":"Mam-looks","Bukhara":"Bookhara","resume":"résumé"}
for k,v in R.items():
    t,n=re.subn(rf"\b{re.escape(k)}\b",v,t); print(k,n)
L=[l.strip() for l in t.splitlines() if l.strip()]
assert not re.search(r"\d","\n".join(L))
open("vo_tts.txt","w",encoding="utf-8",newline="\n").write("\n".join(L)+"\n"); print(len([l for l in L if l!="##"]))
