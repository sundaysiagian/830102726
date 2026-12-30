# J* dari daya poros (slide 111) dan titik impas B100 (slide 112)
W=139.518598995                       # MW, optimum_nominal.json
q=W/0.97/0.42*3.6*1.109/1.05505585262 # MMBtu/jam (HHV)
co2=q*53.06/1000                      # ton/jam
gas=q*9; emisi=co2*86.69*1.10
print("bahan bakar",q,"MMBtu/jam; CO2",co2,"ton/jam")
print("biaya gas",gas,"biaya CO2",emisi,"J*",gas+emisi,"USD/jam")
print("+1 USD/MMBtu:",q," +1 EUR/ton:",co2*1.10)
print("135,8 x 8.000 =",135.8*8000,"USD")
F=lambda i,n:(1-(1+i)**-n)/i
imp=lambda I=100,O=10,i=.10,n=5:I/F(i,n)+O
print("impas acuan",imp()," I=200",imp(200)," OPEX=20",imp(O=20)," 5%",imp(i=.05)," 15%",imp(i=.15)," 3 tahun",imp(n=3))
print("satu alat lagi: 12.899.000 + 4 x 50.000 =",12899000+200000)
