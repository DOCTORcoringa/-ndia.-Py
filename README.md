# ===========================================================
# 👑 INSTALAÇÃO COMPLETA DO PAINEL ÍNDIA — Termux (Android)
# ===========================================================
# Este bloco contém TODOS os comandos necessários + explicações
# Você pode copiar TUDO de uma só vez e colar direto no Termux.
# ===========================================================

# 🔧 1. Atualizar os repositórios e pacotes do Termux
# Isso garante que tudo estará atualizado antes de instalar.
pkg update -y && pkg upgrade -y

# 🔑 2. Dar permissão para o Termux acessar o armazenamento
# Vai aparecer uma janela no Android pedindo permissão → ACEITE.
termux-setup-storage

# 📁 3. Criar pastas padrão para organização (opcional mas recomendado)
mkdir -p ~/downloads
mkdir -p ~/scripts

# 🐍 4. Instalar Python e wget (necessários para executar o painel)
pkg install python wget -y

# 📂 5. Entrar na pasta onde o script será salvo
cd ~/scripts

# 📥 6. Baixar o script direto do GitHub
# O arquivo será salvo com o nome "India.py"
wget -O India.py "https://raw.githubusercontent.com/DOCTORcoringa/-ndia.-Py/refs/heads/main/%C3%8Dndia.py"

# Caso dê erro de certificado SSL, use esta opção alternativa:
# wget --no-check-certificate -O India.py "https://raw.githubusercontent.com/DOCTORcoringa/-ndia.-Py/refs/heads/main/%C3%8Dndia.py"

# 🔓 7. Permitir execução do arquivo (opcional, mas recomendado)
chmod +x India.py

# ▶️ 8. Executar o painel
# Caso "python" não funcione, teste "python3"
python India.py

# ===========================================================
# ✔️ PRONTO! AO EXECUTAR O COMANDO ACIMA, O PAINEL ÍNDIA IRÁ ABRIR
#
# Observações importantes:
# - Se pedir permissão para armazenamento, permita!
# - Se quiser rodar o painel automaticamente ao abrir o Termux,
#   use o comando abaixo:
#
#   echo "python ~/scripts/India.py" >> ~/.bashrc
#
# - Para remover isso depois, edite o arquivo:
#   nano ~/.bashrc
# ===========================================================
