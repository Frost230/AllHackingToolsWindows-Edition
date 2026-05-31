# 🪟 AllHackingTools - Guia de Instalação Windows

## ⚡ Instalação Rápida (5 minutos)

### Opção 1: Script Automático (Recomendado)

#### 1. Baixe e Extraia
```powershell
# Abra PowerShell ou CMD
git clone https://github.com/mishakorzik/AllHackingTools
cd AllHackingTools
```

#### 2. Execute o Script
```powershell
# PowerShell
powershell -ExecutionPolicy Bypass -File start.ps1

# OU CMD (Batch)
start.bat
```

**Pronto! O script faz todo o resto automaticamente.**

---

## 📋 Instalação Manual (Passo a Passo)

### Pré-requisitos

1. **Python 3.8+**
   - Baixe em: https://www.python.org/downloads/
   - ✅ Marque "Add Python to PATH"
   - ✅ Marque "Install pip"

2. **Git**
   - Baixe em: https://git-scm.com/download/win

3. **PowerShell 5.0+** (Já vem no Windows 10/11)

### Passo 1: Abrir Terminal

#### PowerShell (Recomendado)
- Pressione `Win + X` → Selecione `Windows PowerShell`

#### CMD
- Pressione `Win + R` → Digite `cmd` → Enter

#### Alternativa: Git Bash
- Clique direito em uma pasta → `Git Bash Here`

### Passo 2: Clonar Repositório

```powershell
git clone https://github.com/mishakorzik/AllHackingTools
cd AllHackingTools
```

### Passo 3: Verificar Python

```powershell
python --version
pip --version
```

**Esperado:**
```
Python 3.8.x ou superior
pip 20.0 ou superior
```

### Passo 4: Instalar Dependências

```powershell
pip install -r requirements.txt
```

**Se tiver erro, tente:**
```powershell
python -m pip install --upgrade pip
pip install --force-reinstall -r requirements.txt
```

### Passo 5: Executar o Programa

```powershell
python MainMenu.py
```

---

## 🆘 Solução de Problemas

### ❌ "Python is not recognized"

**Solução:**
1. Pressione `Win + X` → `Ajustes Avançados do Sistema`
2. Clique em `Variáveis de Ambiente`
3. Clique em `Novo` (em Variáveis do Usuário)
4. Nome: `PATH`
5. Valor: `C:\Users\SEU_USUARIO\AppData\Local\Programs\Python\Python311`
   - Adapte para sua versão do Python
6. Clique em `OK` → `OK` → `OK`
7. Reinicie PowerShell/CMD

**Verificar:**
```powershell
python --version
```

---

### ❌ "ModuleNotFoundError: No module named 'requests'"

**Solução:**

```powershell
# Método 1: Reinstalar
pip install --force-reinstall -r requirements.txt

# Método 2: Instalar manualmente
pip install requests beautifulsoup4 colorama

# Método 3: Atualizar pip
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

### ❌ "ExecutionPolicy: Bloqueado"

**Se ver erro ao rodar `start.ps1`:**

```powershell
# Opção 1: Contornar (temporário)
powershell -ExecutionPolicy Bypass -File start.ps1

# Opção 2: Permitir permanentemente (recomendado)
# Abra PowerShell como Administrador e execute:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

### ❌ "git: command not found"

**Solução:**
1. Baixe Git de: https://git-scm.com/download/win
2. Instale com as opções padrão
3. Reinicie PowerShell/CMD

**Verificar:**
```powershell
git --version
```

---

### ❌ Erro de Acesso Negado (Permission Denied)

**Se ver erro ao criar arquivos:**

```powershell
# Opção 1: Executar como Administrador
# Clique direito em PowerShell → Executar como Administrador

# Opção 2: Mudar pasta para Desktop
cd Desktop
git clone https://github.com/mishakorzik/AllHackingTools
cd AllHackingTools
```

---

### ❌ "Acesso à Internet bloqueado"

**Solução: Usar proxy**

```powershell
# Configure proxy do Windows
pip install -r requirements.txt --proxy [user:passwd@]proxy.server:port

# Exemplo:
pip install -r requirements.txt --proxy usuario:senha@proxy.empresa.com:8080
```

---

### ❌ Erro: "The specified module could not be found"

**Solução:**

```powershell
# Atualize tudo
python -m pip install --upgrade pip setuptools wheel
pip install --upgrade --force-reinstall -r requirements.txt
```

---

## ⚙️ Configuração Avançada

### Criar Alias no PowerShell

1. Abra PowerShell como Administrador
2. Execute:

```powershell
# Editar perfil
notepad $PROFILE
```

3. Cole isso no final do arquivo:

```powershell
# AllHackingTools Alias
function allhacking { 
    $path = "C:\Users\$env:USERNAME\Desktop\AllHackingTools\MainMenu.py"
    if (Test-Path $path) {
        python $path
    } else {
        Write-Host "AllHackingTools not found!"
    }
}

function allhacking-start {
    $path = "C:\Users\$env:USERNAME\Desktop\AllHackingTools\start.ps1"
    if (Test-Path $path) {
        powershell -ExecutionPolicy Bypass -File $path
    }
}
```

4. Salve: `Ctrl + S`

5. Execute:
```powershell
. $PROFILE
```

6. Agora você pode rodar de qualquer lugar:
```powershell
allhacking
# ou
allhacking-start
```

---

### Criar Atalho no Desktop

1. Clique direito no Desktop
2. Novo → Atalho
3. Locação do item:
   ```
   powershell -ExecutionPolicy Bypass -File "C:\Caminho\Para\AllHackingTools\start.ps1"
   ```
4. Nome: `AllHackingTools`
5. Clique em Avançado → Marque "Executar como Administrador"
6. Pronto! Use o atalho para iniciar

---

### Criar Atalho no Menu Iniciar

1. Pressione `Win` → Procure por `AllHackingTools`
2. Clique direito → Fixar na Tela Inicial
3. Ou crie um atalho em:
   ```
   C:\Users\USUARIO\AppData\Roaming\Microsoft\Windows\Start Menu\Programs
   ```

---

## 🔐 Dicas de Segurança para Windows

### 1. Use Uma Máquina Virtual
```powershell
# Recomendado: VirtualBox ou Hyper-V
# Crie uma VM com Windows 10/11 limpa
```

### 2. Use VPN Sempre
- ExpressVPN
- NordVPN
- ProtonVPN
- Windscribe (gratuita)

### 3. Desabilite Antivírus (Temporariamente)
```powershell
# CUIDADO: Somente em VM de teste!
# Abra PowerShell como Administrador:
Set-MpPreference -DisableRealtimeMonitoring $true

# Para reabilitar:
Set-MpPreference -DisableRealtimeMonitoring $false
```

### 4. Faça Backup
```powershell
# Antes de usar, faça backup
robocopy C:\Backup C:\Restore /MIR
```

---

## 🚀 Comandos Úteis

### Atualizar Dependências
```powershell
pip install --upgrade -r requirements.txt
```

### Limpar Cache
```powershell
pip cache purge
rmdir /s /q %AppData%\pip
```

### Reinstalar Tudo do Zero
```powershell
# Desinstalar
pip uninstall -r requirements.txt -y

# Reinstalar
pip install -r requirements.txt
```

### Verificar Versão do Python
```powershell
python --version
python -c "import sys; print(sys.executable)"
```

### Ver Pacotes Instalados
```powershell
pip list
```

---

## 📚 Links Úteis

| Recurso | Link |
|---------|------|
| Python Download | https://www.python.org/downloads/ |
| Git Download | https://git-scm.com/download/win |
| Repositório | https://github.com/mishakorzik/AllHackingTools |
| Issues | https://github.com/mishakorzik/AllHackingTools/issues |
| VPN Recomendada | https://www.protonvpn.com/ |
| VirtualBox | https://www.virtualbox.org/wiki/Downloads |

---

## ✅ Checklist de Instalação

- [ ] Python 3.8+ instalado
- [ ] Python adicionado ao PATH
- [ ] Git instalado
- [ ] AllHackingTools clonado
- [ ] requirements.txt instalado
- [ ] Primeira execução testada
- [ ] Alias criado (opcional)
- [ ] VPN configurada (recomendado)

---

## 📞 Suporte

Tem problemas? Abra uma issue:
https://github.com/mishakorzik/AllHackingTools/issues

---

**Sucesso na instalação! 🎉**
