# AllHackingTools - Windows Edition

<div align="center">

![Version](https://img.shields.io/badge/Version-2.7.4%20Windows-yellow?style=for-the-badge&logo=windows&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8%2B-red?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-GNU-brightgreen?style=for-the-badge&logo=gnu)
![Platform](https://img.shields.io/badge/Platform-Windows%2010%2F11-blue?style=for-the-badge&logo=windows&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

---

## Frost - Sovietic - Society
**Team Society | Purificanto**

</div>

---

## Sobre o Projeto

AllHackingTools é uma plataforma integrada de ferramentas para testes de penetração, avaliação de segurança e auditoria de infraestrutura de rede. A versão Windows foi desenvolvida para profissionais de segurança que necessitam de ferramentas robustas em ambiente de desktop.

Este projeto está associado à **Frost - Sovietic - Society**, organização dedicada a pesquisa em segurança cibernética, educação e desenvolvimento de metodologias de teste de vulnerabilidades.

> AVISO LEGAL: Este software destina-se exclusivamente a fins educacionais e testes de segurança autorizados. O acesso não autorizado a sistemas de computador constitui crime. O usuário assume total responsabilidade pelo uso inadequado desta ferramenta.

---

## Funcionalidades Principais

Reconhecimento de Informações
- Coleta de dados e análise de IP
- Geolocalização e consulta de dados públicos

Ferramentas de Rede
- Análise de roteadores
- Monitoramento de protocolo Wi-Fi
- Varredura de portas

Email e Servidores
- Exploração de servidores SMTP
- Enumeração de servidores de email

Aplicações Web
- Detecção de SQL Injection
- Análise de Cross-Site Scripting (XSS)
- Fingerprinting de servidores web

Dispositivos Móveis
- Ferramentas para análise Android
- Exploração de câmeras IP

Criptografia
- Rainbow Tables
- Cracking de hashes
- Geração de wordlists

Engenharia Social
- Criação de páginas de phishing
- Reconhecimento em redes sociais
- Análise de dados públicos

Redes e Proxies
- Configuração de proxies
- Gerenciamento de VPN
- Análise de tráfego

---

## Instalação

### Pré-requisitos

- Windows 10 ou superior (64-bit)
- Python 3.8 ou superior
- Git
- Conexão com a Internet

### Processo de Instalação

#### 1. Clonar o Repositório

```powershell
git clone https://github.com/Frost230/AllHackingToolsWindows-Edition
cd AllHackingToolsWindows-Edition
```

#### 2. Verificar Python

```powershell
python --version
pip --version
```

#### 3. Instalar Dependências

```powershell
pip install -r requirements.txt
```

#### 4. Executar Aplicação

```powershell
python MainMenu.py
```

---

## Método Alternativo: Scripts Automáticos

### Via Batch (CMD)

```cmd
start.bat
```

### Via PowerShell

```powershell
powershell -ExecutionPolicy Bypass -File start.ps1
```

Os scripts verificam automaticamente as dependências e as instalam, se necessário.

---

## Configuração em Variáveis de Ambiente

Para facilitar o acesso, configure um alias no PowerShell:

```powershell
# Abra PowerShell como Administrador
notepad $PROFILE

# Adicione a seguinte linha:
function allhacking { python "C:\Users\SeuUsuario\AllHackingTools\MainMenu.py" }

# Salve e execute:
. $PROFILE

# Agora pode executar de qualquer diretório:
allhacking
```

---

## Menu Principal

```
AllHackingTools - Windows Edition
Version 2.7.4

1.  IP Hacking & Network Tools
2.  Router Hacking Tools
3.  Email & Mail Tools
4.  Web Attack Tools
5.  Camera Hacking Tools
6.  Android Tools
7.  SQL Injection Tools
8.  Social Media Hacking
9.  SPAM & DDOS Tools
10. Analytic Tools
11. Dark Web Search
12. Phishing Tools
13. Password Cracking
14. Wordlist Generator
15. XSS Attack Tools
16. Discord Tools
17. Telegram Tools
18. Other Tools
19. Termux Simulator
20. Settings
21. License Information
22. Exit
```

---

## Solução de Problemas

### Python não reconhecido

Adicione Python ao PATH do Windows:
1. Pressione Win+X
2. Selecione "Ajustes Avançados do Sistema"
3. Clique em "Variáveis de Ambiente"
4. Adicione o caminho do Python ao PATH
5. Reinicie o terminal

### Erro de Módulo

```powershell
python -m pip install --upgrade pip
pip install --force-reinstall -r requirements.txt
```

### Erro de Permissão de Execução

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Git não instalado

Baixe de: https://git-scm.com/download/win

Ou use Chocolatey:
```powershell
choco install git
```

---

## Estrutura do Projeto

```
AllHackingTools/
├── MainMenu.py
├── README.md
├── WINDOWS_SETUP.md
├── requirements.txt
├── start.bat
├── start.ps1
├── Files/
│   ├── IpMenu.py
│   ├── RouterMenu.py
│   ├── WebMenu.py
│   ├── PhishingMenu.py
│   ├── SQLinjectionMenu.py
│   └── [outras ferramentas]
├── src/
│   ├── Logo.sh
│   ├── MenuOps.sh
│   └── [scripts auxiliares]
├── Termux-os/
├── Themes/
└── Castom/
```

---

## Boas Práticas de Segurança

1. Execute em máquina virtual isolada
2. Use conexão VPN ou Proxy
3. Mantenha logs de atividades
4. Teste apenas em ambientes autorizados
5. Atualize dependências regularmente

Recomendações de VPN:
- ProtonVPN
- NordVPN
- Windscribe
- ExpressVPN

---

## Contribuições

Para contribuir com o projeto:

1. Faça fork do repositório
2. Crie uma branch para sua feature
3. Realize commit de suas mudanças
4. Faça push para a branch
5. Abra um Pull Request

---

## Reportar Problemas

Problemas e bugs podem ser reportados em:
https://github.com/Frost230/AllHackingToolsWindows-Edition/issues

---

## Changelog - Windows Edition

### v2.7.4 Windows (2026)
- Adaptação completa para Windows 10/11
- Suporte a PowerShell e CMD
- Menu interface reescrita
- Correção de compatibilidade de caminhos
- Documentação expandida

---

## Suporte

| Canal | Link |
|-------|------|
| GitHub | https://github.com/Frost230/AllHackingToolsWindows-Edition |
| Creator | Frost230 |
| Discord | https://discord.gg/k7WruDMbmr |

---

## Licença

GNU General Public License v3.0

```
AllHackingTools - GNU GPL v3
Copyright © 2021-2026 Misha Korzhik
Windows Adaptation © 2026
Desenvolvido em associação com Frost - Sovietic - Society
```

---

## Aviso Legal

Este software é fornecido sem garantias de qualquer tipo. O autor não é responsável por:

- Uso inadequado desta ferramenta
- Danos causados pelo mau uso
- Violação de leis locais ou internacionais
- Acesso não autorizado a sistemas
- Roubo de dados ou informações

O usuário concorda que:
1. Utilizará a ferramenta apenas em sistemas que possui ou tem autorização
2. Testará apenas em ambientes controlados
3. Respeitará todas as legislações aplicáveis
4. Compreende que acesso não autorizado é crime

---

## Créditos

- Autor Original: Misha Korzhik (https://github.com/mishakorzik)
- Adaptação Windows: Frost230 (https://github.com/Frost230)
- Adaptação Windows: Frost - Sovietic - Society
- Comunidade: Contribuidores e reportadores de bugs

---

## Associação

Esta ferramenta está desenvolvida sob os princípios de pesquisa e educação em segurança cibernética da **Frost - Sovietic - Society**, organização dedicada ao avanço do conhecimento em segurança da informação e metodologias de teste de vulnerabilidades.

---

<div align="center">

**Frost - Sovietic - Society**
Segurança Cibernética Avançada

[Voltar ao Topo](#allhackingtools---windows-edition)

</div>
figlet -f modular  AND  toilet -f modular
figlet -f crazy   AND  toilet -f crazy
figlet -f bloody  AND  toilet -f bloody
figlet -f rusto   AND  toilet -f rusto
figlet -f real   AND  toilet -f real
figlet -f pagga  AND  toilet -f pagga
figlet -f block  AND  toilet -f block
```
- [x] system desing
- [x] Mix Tools
- [x] technical support
- [x] In a real break-in
- [x] multi terminal
- [x] terminal customization
- [x] selection of editions
- [x] multifunctional settings
- [ ] fast download i system
- [ ] Automatic

</details>

<details id="missing-code-coverage">
   <summary>qiq more commands</summary>

##### Now when you write the qiq command in the terminal.  Many other teams will show you
##### The main commands should be written without a space, with a drawing, for example: qiq-install
##### When you write qiq-install, it will write to you Enter module name to install and write the name of the module you want to download, for example: git, python, wget

```
>>> qiq-help      :view more qiq info
>>> qiq-update    :update qiq
>>> qiq-version   :view qiq version
>>> qiq-author    :view qiq author
>>> qiq-install   :install packages
>>> qiq-remove    :remove packages
>>> qiq-reinstall :reinstall packages
┐─┐┐ ┬┐─┐┌┐┐┬─┐┌┌┐  ┌─┐┌─┐┌┌┐┌┌┐┬─┐┌┐┐┬─┐┐─┐
└─┐└┌┘└─┐ │ ├─ │││  │  │ ││││││││─┤││││ │└─┐
──┘ ┆ ──┘ ┆ ┴─┘┘ ┆  └─┘┘─┘┘ ┆┘ ┆┘ ┆┆└┘┆─┘──┘
>>> qiq-proces    :view system process
>>> qiq-smalltext :create small logo
>>> qiq-bigtext   :create big logo
>>> qiq-rgb       :create medium colored logo
>>> qiq-rcolor    :create medium rainbow logo
>>> qiq-mysystem  :view my system
>>> qiq-home      :cd to derictory
>>> qiq-usr       :cd to derictory
>>> qiq-bin       :cd to derictory
┬─┐o┌─┐┬  ┬─┐┌┐┐  ┌┐┐┬─┐┐ ┬  ┌─┐┌─┐┌┌┐┌┌┐┬─┐┌┐┐┬─┐┐─┐
├─ ││ ┬│  ├─  │    │││├─ │││  │  │ ││││││││─┤││││ │└─┐
┆  ┆┆─┘┆─┘┴─┘ ┆   ┆└┘┴─┘└┴┆  └─┘┘─┘┘ ┆┘ ┆┘ ┆┆└┘┆─┘──┘
>>> figlet -f Puffy   :no description
>>> figlet -f Bloody  :no description
>>> figlet -f Poison  :no description
>>> figlet -f Block   :no description
>>> figlet -f Avatar  :no description
>>> figlet -f Crazy   :no description
>>> figlet -f Modular :no description
>>> figlet -f Basic   :no description
>>> figlet -f Rusto   :no description
>>> figlet -f Pagga   :no description
┌─┐┌┐┐┬ ┬┬─┐┬─┐  ┌─┐┌─┐┌┌┐┌┌┐┬─┐┌┐┐┬─┐┐─┐
│ │ │ │─┤├─ │┬┘  │  │ ││││││││─┤││││ │└─┐
┘─┘ ┆ ┆ ┴┴─┘┆└┘  └─┘┘─┘┘ ┆┘ ┆┘ ┆┆└┘┆─┘──┘
>>> qiq-AllHackingTools :Install AllHackingTools
>>> qiq-FreeProxy       :Install Free-Proxy
>>> qiq-AdminHack       :Install AdminHack
```
</details>


----
#### When prompted for the download type: Default/Coded

> **Choose which installation is more convenient for you**

> **If you can't download Default then choose: Coded**

> **It is recommended to choose: Default**
----------

<details id="missing-code-coverage">
  <summary>Need Help</summary>

#### Do you need help? Write me on: developer.mishakorzhik@gmail.com  <img width="2.0%" src="https://raw.githubusercontent.com/mishakorzik/mishakorzik.menu.io/master/img/other/envelope-fill.svg"/>
#### And I will consider your letter and problem!

```bash
Emails:
 developer.mishakorzhik@gmail.com

Developers:
 mishakorzhik
```

## Bug?
If the tool fails, follow these steps:

1. Take a screenshot and see the error 
   in detail

2. Contact me through the following 
   email: developer.mishakorzhik@gmail.com  <img width="2.0%" src="https://raw.githubusercontent.com/mishakorzik/mishakorzik.menu.io/master/img/other/envelope-fill.svg"/>

3. Submit the screenshot and explain 
   your problem with that error

</details>

<details id="missing-code-coverage">
  <summary>Versions</summary>

### Version 2.6.3
##### below is a list added in version 2.6

```

Desing:
 Many bugs have been fixed

Tools:
 Added new tools!

#Thanks for reviewing the update list. 
#Bye bye Have a nice day!
```

### Version 2.5.1
##### below is a list added in version 2.5

```

Desing:
 Many bugs have been fixed
 Added New Castomization
 New Loading animation
 Added checking for ping

Build:
 Added new optimization
 Added stabilization
 Added new programming code PHP

#Thanks for reviewing the update list. 
#Bye bye Have a nice day!
```


### Version 2.4
##### below is a list added in version 2.4

```

Tools:
 Many new utilities have been added

Desing:
 Many bugs have been fixed
 Added New Castomization
 Added Castomization for loading

#Thanks for reviewing the update list. 
#Bye bye Have a nice day!
```

### Version 2.3
##### below is a list added in version 2.3

```

Tools:
 Many new utilities have been added

Desing:
 Many bugs have been fixed
 Added New Commands
 Added New Castomization

#Thanks for reviewing the update list. 
#Bye bye Have a nice day!
```

### Version 2.2
##### below is a list added in version 2.2

```bash

Tools:
 Many new utilities have been added

Desing:
 Many bugs have been fixed
 New logo designs were added
 New Menu desings were added
 New AllHackingTools download design 

#Thanks for reviewing the update list. 
#Bye bye Have a nice day!
```

### Version 2.1
##### below is a list added in version 2.1

```bash

Tools:
 Two new menu options have been added
 Many new utilities have been added

Desing:
 Many bugs have been fixed
 Two new logo designs were added

#Thanks for reviewing the update list. 
#Bye bye Have a nice day!
```
[![forthebadge made-with-python](http://ForTheBadge.com/images/badges/made-with-python.svg)](https://www.python.org/)<br/><br/>
</details>

<a id="depencies"></a>

## Dependencies
#### If all this is then you can download!

**Root     : NO ROOT**  <img width="2.0%" src="https://raw.githubusercontent.com/mishakorzik/mishakorzik.menu.io/master/img/other/terminal-fill.svg"/> <br>
**Storage  : 2200 MB**  <img width="2.0%" src="https://raw.githubusercontent.com/mishakorzik/mishakorzik.menu.io/master/img/other/download.svg"/> <br>
**Internet : must be**  <img width="2.0%" src="https://raw.githubusercontent.com/mishakorzik/mishakorzik.menu.io/master/img/other/wifi.svg"/> <br>

#### Okay let's go installing! If it shows Are you rooted? Then ignore it!
---------
## What does it download?

* `git` `python` 
* `wget` `curl`
* `openssh` `php`
* `toilet` `colorama`
* `jq` `apache2`
* `ruby` `ssl`
* `w3m` `figlet`
* `zip` `lolcat`
* `pv` `neofetch`
* `zsh` `ngrok`

#### And more packages!
------
## Donate

**If you want to donate, click on the button**
<a href="https://www.buymeacoffee.com/misakorzik"><img title="Donate" src="https://img.shields.io/badge/Donate-AllHackingTools-yellow?style=for-the-badge&logo=github"></a>

---

## Screenshot <img width="2.1%" src="https://raw.githubusercontent.com/mishakorzik/mishakorzik.menu.io/master/img/other/card-image.svg"/>
#### view a screenshot for AllHackingTools
<br>
<p align="center">
<img width="49.0%" src="https://raw.githubusercontent.com/mishakorzik/mishakorzik.menu.io/master/img/AllHackingToolsImg/img/IMG_20210630_212422.jpg"/> 
<img width="49.0%" src="https://raw.githubusercontent.com/mishakorzik/mishakorzik.menu.io/master/img/AllHackingToolsImg/img/IMG_20210720_144718.jpg"/> 
<img width="49.0%" src="https://raw.githubusercontent.com/mishakorzik/mishakorzik.menu.io/master/img/AllHackingToolsImg/img/IMG_20210630_212448.jpg"/> 
<img width="49.0%" src="https://raw.githubusercontent.com/mishakorzik/mishakorzik.menu.io/master/img/AllHackingToolsImg/img/IMG_20210720_144658.jpg"/> 
</p>

-----
## Download more utility for hacking!

#### uninstall AllHackingTools

* `bash Uninstall/Uninstall.sh`

------

#### It downloads packages and utilities and configures the utilities.

• [Dependencies](#depencies) • [Installing](#installing) • [Options](#viewmenu)

<a id="Translate"></a>
## Translate

<a href="https://github.com/mishakorzik/AllHackingTools/blob/main/.github/README_Ukraine.md"><img title="Ukraine" src="https://img.shields.io/badge/Translate%20to-Ukraine-inactive?style=for-the-badge&logo=google-translate"></a>
<a href="https://github.com/mishakorzik/AllHackingTools/blob/main/.github/README_Russia.md"><img title="Russian" src="https://img.shields.io/badge/Translate%20to-Russian-inactive?style=for-the-badge&logo=google-translate"></a>

## Find Me 
[![Github](https://img.shields.io/badge/Reddit-MishaKorzhik-red?style=for-the-badge&logo=reddit)](https://www.reddit.com/u/Necessary_Mammoth368?utm_medium=android_app&utm_source=share)
[![Github](https://img.shields.io/badge/GitHub-MishaKorzhik-yellow?style=for-the-badge&logo=github)](https://github.com/mishakorzik)
[![Github](https://img.shields.io/badge/Twitter-MishaKorzhik-blue?style=for-the-badge&logo=twitter)](https://twitter.com/MishaKorzhik)
[![Github](https://img.shields.io/badge/Discord-He1Zen-blue?style=for-the-badge&logo=discord)](https://discord.gg/xwpMuMYW57)

## I recommend watching

1.<a href="https://github.com/mishakorzik/mtunn">mtunn - open http, tcp ports to internet. </a> <br>
2.<a href="https://github.com/mishakorzik/Gmail-Hack">Gmail-Hack - Easy email hacking</a> <br>
3.<a href="https://github.com/mishakorzik/AdminHack">AdminHack - Hacking bad sites</a> <br>
4.<a href="https://github.com/mishakorzik/Infect">Infect - Easy virus creation</a> <br>
5.<a href="https://github.com/mishakorzik/Free-Proxy">Free-Proxy - Lots of free proxy servers</a> <br>
6.<a href="https://github.com/mishakorzik/IpHack">IpHack - Easy Tracking smartphones</a> <br>
7.<a href="https://github.com/mishakorzik/UserFinder">UserFinder - Find users in social</a> <br>
8.<a href="https://github.com/mishakorzik/Ultra-DDos">Ultra-DDos - Hing ddos bad sites</a> <br>

#### Here are the repositories that I recommend you look at. below are people who liked and forked the repository

-------------

**Repository Views** ![Views](https://profile-counter.glitch.me/AllHackingTools/count.svg)

---------------------------
<img src="https://github-readme-stats.vercel.app/api?username=mishakorzik&show_icons=true&theme=default&line_height=25&layout=compact" /></p>

## Supporters
[![Stargazers repo roster for @mishakorzik/AllHackingTools](https://reporoster.com/stars/mishakorzik/AllHackingTools)](https://github.com/mishakorzik/AllHackingTools/stargazers)
[![Forkers repo roster for @mishakorzik/AllHackingTools](https://reporoster.com/forks/mishakorzik/AllHackingTools)](https://github.com/mishakorzik/AllHackingTools/members)

