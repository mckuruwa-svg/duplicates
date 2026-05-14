sd = {"id1" : {"name" : "sara", "class": "V", "subject integrtion" : "english, math, science"}, "id2" : {"name" : "david", "class": "V", "subject integrtion" : "english, math, science"}, "id3" : {"name" : "sara", "class": "V", "subject integrtion" : "english, math, science"}, "id4" : {"name" : "surya", "class": "V", "subject integrtion" : "english, math, science"},}
r = {}
sk = []
for sd, d in sd.items():
    uk = (d["name"], d["class"], d["subject integrtion"])
    if uk not in sk :
        sk.append(uk)
        r[sd] = d
for k, v in r.items():
    print(k, ":", v) 


