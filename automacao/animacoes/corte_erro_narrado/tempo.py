# narração: (inicio_fonte, fim_fonte, pausa_depois, texto)
S=[(.53,3.42,.22,"Tem um erro escondido dentro dessa parede."),(3.88,7.14,.3,"E o dono da casa só descobriu depois que o gesso fechou."),
(7.72,9.05,.2,"Primeira noite de filme."),(9.51,10.28,.3,"Ele senta,"),(10.55,11.42,.25,"liga o som..."),(11.72,13.25,1.15,"e a caixa começa a chiar."),
(13.93,15.07,.3,"Ele trocou a caixa."),(15.43,16.47,.35,"Trocou o aparelho."),(16.94,18.46,.4,"E o chiado continuou lá."),
(18.83,19.66,.25,"Sabe por quê?"),(20.11,22.02,1.0,"Então vamos desmontar essa parede."),
(22.62,23.23,.25,"Olha isso."),(23.73,26.6,.3,"O fio do som passou grudado no fio da energia."),(27.12,30.44,.4,"E a energia pode jogar ruído bem dentro da sua música."),
(31.1,33.28,.2,"Pra arrumar agora, só tem um jeito:"),(33.62,34.55,1.35,"quebrar tudo."),
(34.88,37.74,.3,"Mas com a parede aberta, era simples."),(38.11,39.85,.35,"A energia sobe por um cano."),(40.33,41.6,.15,"O som vai por outro,"),(41.76,42.5,.4,"separado."),
(43.03,45.0,.25,"A rede vai por cabo até o teto,"),(45.36,47.28,.5,"e o Wi-Fi chega na casa toda."),
(47.79,49.1,.2,"E fica mais um cano,"),(49.38,50.77,.35,"esperando a automação."),(51.26,52.65,.25,"Porque a tecnologia muda."),(52.96,53.88,.6,"A parede, não."),
(54.33,54.95,.15,"Aí sim,"),(55.18,56.13,.5,"fecha o gesso."),(56.5,57.42,.12,"E com um toque,"),(57.6,58.72,.12,"a cortina fecha,"),(58.94,59.89,.12,"a luz abaixa"),(60.06,61.17,.25,"e o cinema começa."),(61.48,62.61,.7,"Sem chiado nenhum."),
(63.06,64.52,.25,"Vai construir ou reformar?"),(64.86,66.13,.1,"Não fecha a parede"),(66.31,69.17,.25,"antes de mostrar esse vídeo pro seu eletricista."),(69.51,70.42,.45,"Salva agora."),
(72.01,74.89,.15,"E se quiser o projeto certo antes do gesso,"),(75.19,76.4,.15,"comenta PROJETO,"),(76.65,77.86,1.4,"que a MOVE te ajuda.")]
I=[];t=.12
for a,b,p,x in S:I.append((round(t,3),round(t+b-a,3)));t+=b-a+p
DUR=round(t*30)/30
if __name__=='__main__':
    for i,(k,s) in enumerate(zip(I,S)):print(i,k,s[3])
    print(DUR)
