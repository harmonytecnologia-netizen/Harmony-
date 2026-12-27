# narracao: (inicio_fonte, fim_fonte, pausa_depois, texto)
S=[(.52,3.97,.3,"Tem uma caixa de som escondida nessa parede."),(4.97,5.70,.45,"Consegue achar?"),
(6.48,8.19,.3,"A visita não conseguiu."),(8.91,10.25,.2,"Olhou atrás do sofá..."),(10.64,11.65,.2,"atrás da planta..."),(11.98,13.10,.25,"embaixo da TV..."),(13.55,14.21,.35,"e nada!"),
(15.19,17.53,.35,"E a música tocando na sala inteira."),(18.29,20.18,.3,"Aí ela encostou a mão na parede..."),(20.57,22.15,.4,"e a parede estava vibrando!"),
(23.17,24.92,.3,"Calma, não é fantasma."),(25.6,26.96,.4,"Vamos tirar as camadas."),(27.48,28.66,.35,"Primeiro sai a tinta."),(29.19,32.45,.3,"Depois, uma camada de massa com uns dois milímetros."),(33.06,34.88,.3,"E atrás dela... olha só:"),(35.34,35.99,.6,"a caixa!"),
(36.64,39.6,.3,"Só que essa não tem tela, nem cone aparecendo."),(40.45,42.46,.35,"A frente é um painel liso."),(43.14,46.4,.35,"Atrás dele, um motorzinho faz o painel tremer."),(47.03,50.05,.3,"E aí, a própria parede vira o alto-falante!"),
(50.64,53.17,.3,"Mas tem um segredo que quase ninguém conta."),(53.85,57.37,.4,"Se a massa ficar grossa demais, o som sai abafado."),(58.0,59.94,.25,"E o grave forte pede ajuda:"),(60.45,63.26,.3,"um subwoofer, escondido dentro do móvel."),
(63.94,65.85,.35,"Por isso, tudo se decide na obra."),(66.46,67.19,.4,"Passa o cabo."),(67.72,70.24,.4,"Encaixa o painel, no nível da parede."),(70.82,71.87,.4,"Aí vem a massa..."),(72.2,72.8,.4,"a lixa..."),(73.16,73.85,.5,"e a tinta."),
(74.42,75.54,.4,"E a caixa some!"),(76.08,77.22,.25,"Fica só a parede..."),(77.53,78.26,.6,"e a música."),
(78.66,81.09,.3,"E você, teria uma dessas em casa?"),(81.58,84.89,.35,"Manda pra quem não aguenta mais ver caixa de som na sala."),(85.53,88.12,.2,"E se quiser saber se dá pra fazer na sua casa,"),(88.58,89.87,.2,"comenta INVISÍVEL,"),(90.37,91.55,1.35,"que a MOVE te ajuda.")]
S=[(round(a/1.05,3),round(b/1.05,3),p,x) for a,b,p,x in S]   # voz 5% mais rapida (atempo)
I=[];t=.12
for a,b,p,x in S:I.append((round(t,3),round(t+b-a,3)));t+=b-a+p
DUR=round(t*30)/30
if __name__=='__main__':
    for i,(k,s) in enumerate(zip(I,S)):print(i,k,s[3])
    print(DUR)
