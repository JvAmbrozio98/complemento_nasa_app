import streamlit as st

st.set_page_config(layout='centered')

st.header("Nasa Space Apps Challenge 🚀 ")

st.subheader("Conhecendo o evento")

st.write('O NASA Space Apps Challenge é o maior hackathon do mundo, onde equipes colaboram para desenvolver soluções para desafios globais usando dados abertos da NASA e de agências parceiras, cobrindo temas como ciência da Terra e do espaço, tecnologia, e inovação. O evento, que ocorre anualmente, é aberto a todas as idades e níveis de experiência, e o maior objetivo é conectar pessoas para criar soluções para problemas reais e fomentar a inovação de forma gratuita e colaborativa.')

st.subheader("Quem somos")

st.write('Somos a Ferroada Espacial, equipe multidisciplinar, apaixonada por inovação e movida pelo propósito de resolver desafios do mundo real. Nossa missão é transformar os complexos e poderosos dados da NASA em soluções acessíveis, impactantes e, acima de tudo, humanas. Nossos interesses se encontram na intersecção entre sustentabilidade, agricultura, ciência de dados, educação e o desenvolvimento de jogos (gamification) como ferramenta para a mudança. Acreditamos que a melhor forma de conscientizar sobre um problema é permitir que as pessoas o vivenciem de forma interativa. Nossas competências: Design e Experiência do Usuário (UX/UI), Programação e T.I., Análise de Dados, Visão Estratégica e Empreendedorismo, Criatividade e Resiliência. Nossa maior força é a "força de vontade" e a paixão que nos movem para transformar uma ideia ambiciosa em um resultado concreto.')

st.subheader('About the Challenge')

st.write('The agriculture community faces the challenge of integrating technology and data to enhance sustainable farming practices. Simulating key farming activities like fertilizing, irrigating, and livestock management using real-world NASA satellite imagery and climate data can enable better understanding of the impacts of these variables on crop production. Your challenge is to create an engaging educational game that effectively utilizes NASA’s open data sets to simulate farming scenarios and enables players to learn how this data can inform innovative, sustainable, agricultural methods. (Earth Science Division)')

st.subheader("Oque fizemos")

st.write("Durante o desenvolvimento do projeto, buscamos criar uma experiência que unisse educação, ciência e tecnologia de forma envolvente. Para isso, estruturamos o trabalho em três partes principais que se complementam e tornam o jogo mais realista e interativo. Primeiro, desenvolvemos um aplicativo para coleta e processamento de dados de satélite da NASA. Essa ferramenta permite extrair informações ambientais como temperatura, umidade do solo, vegetação e condições climáticas, dados fundamentais para simular de maneira fiel o ambiente em que as colmeias se encontram. Assim, o comportamento do jogo se baseia em dados reais, aproximando os jogadores da realidade das práticas agrícolas e apícolas. Em seguida, criamos uma tela de métricas e monitoramento, responsável por exibir indicadores de desempenho tanto do jogador quanto das condições do ambiente. Nessa interface, é possível visualizar a produtividade das colmeias, os níveis de mel, a variação climática e outros fatores que influenciam diretamente no sucesso das decisões tomadas durante o jogo. Essa etapa tem como objetivo estimular a análise e a tomada de decisão baseada em dados, reforçando o aspecto educativo da aplicação. Por fim, desenvolvemos o jogo propriamente dito, uma simulação interativa em que o jogador precisa gerenciar suas colmeias, decidir quando e onde movê-las, e adaptar suas estratégias conforme as mudanças de estação e os dados ambientais. A dinâmica combina entretenimento e aprendizado, permitindo compreender como a análise de dados e a observação das condições naturais podem contribuir para uma apicultura mais sustentável e eficiente. Com essa integração entre dados da NASA, análise visual e mecânica de jogo, o projeto se tornou uma ferramenta inovadora que demonstra, de forma lúdica e acessível, o poder dos dados espaciais no apoio à agricultura e à preservação ambiental.  ")

st.subheader("Nossos Links:")

with st.expander(label="Nosso aplicativo de medição"):
    st.image("geopoints.png")
    st.write("O SpacePoints é um projeto que une dados reais de satélite da NASA com mecânicas de simulação para criar uma experiência educativa e interativa voltada à apicultura sustentável. ")
    st.link_button("Confira","https://spacepoints-dqjtckngx9yoti6k7appukb.streamlit.app/")

with st.expander(label="Nosso jogo"):
    st.image("geopoints.png")
    st.write(" O **SpacePoints** é um jogo educativo onde o jogador gerencia colmeias e decide onde movê-las para produzir mais mel. As condições do ambiente mudam conforme as estações, e os dados de satélite da NASA influenciam o clima e a vegetação, tornando a simulação mais realista e divertida.")
with st.expander(label="Nossa dash com métricas do jogo"):
    st.image("dashboards.png")
    st.write(" A dashboard do SpacePoints mostra de forma clara o desempenho do jogador no jogo. Ela apresenta a média de ecopoints, moedas, tempo e número de partidas, além de gráficos que mostram a evolução dos resultados ao longo do tempo. Também exibe quais culturas foram mais escolhidas, como os recursos foram gastos e o tipo de vitória mais comum. Tudo isso ajuda o jogador a entender seu progresso e o impacto de suas decisões nas colmeias e no ambiente. ")