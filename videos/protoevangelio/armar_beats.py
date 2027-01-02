import json
Y=[("y1","La primera promesa de un salvador, según los cristianos, no se la dicen a Adán ni a Eva:","La primera *promesa de un salvador*, según los cristianos, no se la dicen a Adán ni a Eva:"),
("y2","¡se la dicen a la serpiente!","¡se la dicen a *la serpiente*!"),
("y3","En Génesis tres, los dos acaban de comer del fruto prohibido,","En Génesis~3, los dos acaban de comer del *fruto prohibido*,"),
("y4","y cuando llega la sentencia, la primera es para ella.","y cuando llega la *sentencia*, la primera es para ella."),
("y5","En el versículo quince, Dios pone enemistad entre la serpiente y la mujer, y entre sus descendencias,","En el versículo~15, Dios pone *enemistad* entre la serpiente y la mujer, y entre sus descendencias,"),
("y6","y le anuncia: él te herirá en la cabeza, y tú lo herirás en el talón.","y le anuncia: \"Él te herirá en la *cabeza*, y tú lo herirás en el *talón*\"."),
("y7","¿Y quién es ese él? Para Lutero, una sola persona: Cristo.","¿Y quién es ese él? Para Lutero, una sola persona: *Cristo*."),
("y8","Calvino lee ahí a toda la descendencia de Eva,","Calvino lee ahí a *toda la descendencia* de Eva,"),
("y9","pero como no todos vencen a Satanás, dice que la victoria es de uno solo, y también llega a Cristo.","pero como no todos vencen a Satanás, dice que la victoria es de *uno solo*, y también llega a Cristo."),
("y10","Por eso la herida del talón se entiende como la cruz: Jesús muere, ¡pero al tercer día resucita!","Por eso la herida del talón se entiende como *la cruz*: Jesús muere, ¡pero al tercer día *resucita*!"),
("y11","Y la de la cabeza es la derrota de Satanás. Pablo usa esa imagen en Romanos dieciséis, versículo veinte: el Dios de paz aplastará pronto a Satanás.","Y la de la cabeza es la *derrota de Satanás*. Pablo usa esa imagen en Romanos~16:20: \"el Dios de paz *aplastará* pronto a Satanás\"."),
("y12","De ahí viene el nombre protoevangelio, o sea, primer evangelio.","De ahí viene el nombre protoevangelio, o sea, *\"primer evangelio\"*."),
("y13","En muchos cuadros, la que pisa a la serpiente es María, aunque el hebreo dice \"él\".","En muchos cuadros, la que pisa a la serpiente es María, aunque *el hebreo dice él*."),
("y14","¿Sabés cómo una sola letra cambió ese \"él\" por \"ella\"?","¿Sabés cómo *una sola letra* cambió ese él por ella?")]
T=[("t1","Hacia el año ciento ochenta, Ireneo de Lyon lee una maldición contra una serpiente,","Hacia el año 180, Ireneo de Lyon lee una *maldición* contra una serpiente,"),
("t2","¡y escribe que ahí está anunciado Jesús!","¡y escribe que ahí está *anunciado Jesús*!"),
("t3","Está en el tercer capítulo de la Biblia, cuando Adán y Eva ya comieron del fruto.","Está en el *tercer capítulo* de la Biblia, cuando Adán y Eva ya comieron del fruto."),
("t4","A la serpiente le toca arrastrarse y comer polvo,","A la serpiente le toca arrastrarse y *comer polvo*,"),
("t5","y en Génesis tres, quince, Dios le habla del descendiente de la mujer:","y en Génesis~3:15, Dios le habla del *descendiente de la mujer*:"),
("t6","él te herirá en la cabeza, y tú lo herirás en el talón.","\"Él te herirá en la *cabeza*, y tú lo herirás en el *talón*\"."),
("t7","Ireneo lo une con Gálatas cuatro, donde Pablo dice que Dios envió a su Hijo, nacido de mujer.","Ireneo lo une con Gálatas~4, donde Pablo dice que Dios envió a su Hijo, *nacido de mujer*."),
("t8","Más de mil trescientos años más tarde, Lutero enseña lo mismo: ese descendiente es Cristo.","Más de *1.300 años* más tarde, Lutero enseña lo mismo: ese descendiente es Cristo."),
("t9","Calvino lo discute: para él, la palabra habla de toda la descendencia de Eva,","*Calvino lo discute*: para él, la palabra habla de toda la descendencia de Eva,"),
("t10","pero si no todos le ganan a Satanás, la victoria tiene que ser de uno, y ahí él también llega a Cristo.","pero si no todos le ganan a Satanás, la victoria tiene que ser *de uno*, y ahí él también llega a Cristo."),
("t11","La lectura rabínica, en cambio, ve a la humanidad entera, sin Mesías.","La lectura rabínica, en cambio, ve a *la humanidad entera*, sin Mesías."),
("t12","¿Y las dos heridas? Para los cristianos, la del talón es la cruz, y Jesús resucita al tercer día.","¿Y las dos heridas? Para los cristianos, la del talón es *la cruz*, y Jesús *resucita* al tercer día."),
("t13","La de la cabeza es la derrota del diablo: Primera de Juan tres, ocho dice que el Hijo de Dios vino a destruir sus obras.","La de la cabeza es la *derrota del diablo*: 1~Juan~3:8 dice que el Hijo de Dios vino a destruir sus obras."),
("t14","Igual, en muchos cuadros la que pisa a la serpiente es María.","Igual, en muchos cuadros la que pisa a la serpiente *es María*."),
("t15","¿Sabés qué letra cambió para que diga \"ella\", si el hebreo dice \"él\"?","¿Sabés *qué letra* cambió para que diga ella si el hebreo dice él?")]
I=[("i1","Una herida en el talón y otra en la cabeza: ahí los cristianos ven la cruz.","Una herida en el *talón* y otra en la *cabeza*: ahí los cristianos ven la cruz."),
("i2","Está en Génesis tres, quince, cuando Dios le dice a la serpiente qué va a pasar con el descendiente de la mujer:","Está en Génesis~3:15, cuando Dios le dice a la serpiente qué va a pasar con el *descendiente de la mujer*:"),
("i3","él te herirá en la cabeza, y tú lo herirás en el talón.","\"Él te herirá en la *cabeza*, y tú lo herirás en el *talón*\"."),
("i4","El talón herido es la crucifixión: Jesús muere, ¡pero resucita!","El talón herido es la crucifixión: Jesús muere, *¡pero resucita!*"),
("i5","La cabeza herida es el diablo vencido, y Hebreos dos, catorce dice que Jesús lo vence con su propia muerte.","La cabeza herida es el diablo vencido, y Hebreos~2:14 dice que Jesús lo vence con *su propia muerte*."),
("i6","Por eso Lutero enseña que ese \"él\" es Cristo, y nadie más.","Por eso Lutero enseña que ese él es *Cristo*, y nadie más."),
("i7","Y si el hebreo dice \"él\", ¿sabés por qué en tantos cuadros la que pisa a la serpiente es María?","Y si el hebreo dice él, ¿sabés *por qué* en tantos cuadros la que pisa a la serpiente es María?")]
for n,B in(("yt",Y),("tt",T),("ig",I)):
    json.dump([dict(id=a,text=b,sub=c) for a,b,c in B],open(f"beats_{n}.json","w"),ensure_ascii=False,indent=1)
bl=[["y1","y2"],["y3","y4"],["y5","y6"],["y7"],["y8","y9"],["y10"],["y11"],["y12"],["y13","y14"],
["t1","t2"],["t3","t4"],["t5","t6"],["t7"],["t8"],["t9","t10"],["t11"],["t12"],["t13"],["t14","t15"],
["i1"],["i2","i3"],["i4"],["i5"],["i6"],["i7"]]
p=dict(modo="narrar",voz="maestra_b",semilla=22,maquinas=6,tomas=4,beats=[dict(id=a,text=b) for a,b,_ in Y+T+I],bloques=bl)
assert sorted(sum(bl,[]))==sorted(b["id"] for b in p["beats"])
json.dump(p,open("/home/claude/animacion-/voz/pedidos/protoevangelio1.json","w"),ensure_ascii=False,indent=1)
