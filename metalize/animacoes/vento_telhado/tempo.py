# narracao: (inicio_fonte, fim_fonte, pausa_depois, texto)
S=[(.0,1.83,.25,"Esse telhado não caiu."),(2.42,3.0,.35,"Ele voou!"),(3.45,5.1,.3,"Foi numa noite de temporal."),(5.58,7.44,.35,"O vento levou o telhado inteiro."),(7.96,9.13,.2,"E o barracão do lado..."),(9.52,10.39,.35,"nem se mexeu."),
(10.89,11.69,.2,"Mesma chuva."),(12.06,12.84,.25,"Mesmo vento."),(13.28,14.34,.35,"Então, o que mudou?"),(14.84,17.92,.3,"Muita gente acha que o vento empurra o telhado pra baixo."),(18.46,19.24,.3,"É o contrário!"),
(19.67,20.87,.2,"Ele passa por cima..."),(21.19,22.75,.25,"e puxa o telhado pra cima."),(23.25,24.95,.35,"Parecido com a asa de um avião."),(25.52,27.77,.25,"E se o portão estiver aberto, piora."),(28.18,30.36,.3,"O vento entra, e empurra por dentro."),
(30.84,32.56,.25,"Um puxa, o outro empurra."),(32.97,33.78,.3,"E quem segura?"),(34.19,37.01,.3,"Uma corrente, escondida na estrutura."),(37.44,39.79,.25,"O parafuso prende a telha na terça."),(40.21,41.95,.25,"A terça prende na tesoura."),(42.38,43.96,.25,"A tesoura, na coluna."),
(44.35,47.27,.3,"E a coluna, no chumbador, preso no concreto."),(47.74,49.03,.25,"Se um elo for fraco..."),(49.37,50.19,.4,"o vento acha."),(50.74,51.99,.25,"E tá vendo esse X?"),(52.37,53.30,.25,"Não é enfeite."),(53.77,56.94,.35,"Ele trava o barracão, pra estrutura não entortar."),
(57.46,59.59,.25,"No que voou, faltava parafuso."),(60.01,61.74,.35,"E o X? Ninguém colocou."),(62.3,64.49,.25,"Barracão bom não é o mais pesado."),(64.88,66.19,.35,"É o mais bem amarrado!"),(66.62,68.79,.25,"Agora olha pra cima, aí no seu."),(69.24,69.86,.35,"Tem o X?"),
(70.22,72.32,.2,"Se não tem, ou se ficou na dúvida,"),(72.56,73.86,.25,"comenta BARRACÃO,"),(74.29,75.88,1.5,"que a Metalize te explica.")]
S=[(round(a/1.05,3),round(b/1.05,3),p,x) for a,b,p,x in S]   # voz 5% mais rapida
I=[];t=.08
for a,b,p,x in S:I.append((round(t,3),round(t+b-a,3)));t+=b-a+p
DUR=round(t*30)/30
if __name__=='__main__':
    for i,(k,s) in enumerate(zip(I,S)):print(i,k,s[3])
    print(DUR)
