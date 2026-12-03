# Logica_de_programacao
Conteúdo do curso de Lógica de Programação do instituto IJCPM-Riomar Kennedy, ministrado pelo Prof. Eugenio.

 # comandos iniciais do git 
 
 # clonar iniciais do git

 ## clonar
 git clone
 <!-- para clonar o caminho do repositorio utilize [SHIFIT] + [INSERT]-->

 # PRIMEIRA CONEXAO DO USUARIO DO REPOSITORIO 
 <!-- no terminal digite o 1 comando e tecle ENTER -->
 git config --global user.email "gabrieledesousabatista@gmail.com"
 git config --global user.name "gaab011"

 <!-- é muito importante estar conectado no github para o sistema permitir atualização. -->

 ## ROTINA PARA ATUALIZAR O REPOSITORIO
 git add .
 git commit -m "nome da atualização"
 git push
 
 ## ROTINA PARA ATUALIZAR LOCAL (DOWNLOAD)
 git pull origin main

 o main é o branch principal do repositório 

 ## USO DE BRANCH
 git branch 
 <!-- listar as branch (ramos da arvore principal) -->

 git switch -c nomebranch
 <!-- criar uma nova branch -->

 git switch nomedabranch
 <!-- para mudar o nome da branch -->

 git push -u origin nomedabranch
 <!-- sempre na primeira vez, depois só use o git push -->

 