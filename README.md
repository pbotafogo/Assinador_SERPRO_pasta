# Assinador de PDFs - SERPRO

Sistema automatizado para assinatura digital de múltiplos arquivos PDF utilizando o Assinador SERPRO.

## 📋 Características

- ✅ Seleção de pasta com múltiplos PDFs via interface gráfica
- ✅ Processamento em lote de documentos
- ✅ Compressão automática de arquivos grandes
- ✅ Autorização automática do assinador no navegador
- ✅ Relatório detalhado de processamento
- ✅ Salvamento organizado em pasta separada

## 🚀 Instalação

### Pré-requisitos
- Python 3.8 ou superior
- Assinador SERPRO instalado e em execução

### Instalação Automática (Recomendado)

1. Execute o instalador:
```batch
instalar.bat
```

Este script irá:
- Criar o ambiente virtual
- Instalar todas as dependências automaticamente

### Instalação Manual

```batch
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

## 📦 Dependências

- `websockets` - Comunicação WebSocket com o assinador
- `PyMuPDF (fitz)` - Processamento e compressão de PDFs
- `Pillow (PIL)` - Processamento de imagens

## 🎯 Como Usar

### Execução Automática (Recomendado)

Basta dar duplo clique em:
```
executar.bat
```

### Execução Manual

```batch
# Ativar ambiente virtual
venv\Scripts\activate

# Executar o programa
python websock_test.py
```

## 📝 Fluxo de Trabalho

1. **Seleção de Pasta**: Escolha a pasta contendo os PDFs
2. **Autorização**: O navegador abrirá para autorizar o assinador
3. **Processamento**: Cada PDF será processado automaticamente
4. **Compressão**: Se necessário, PDFs grandes serão comprimidos
5. **Resultado**: Arquivos assinados salvos em `PDFs_Assinados/`

## 🔧 Estrutura do Projeto

```
ASSINADOR_SERPRO_ESTUDO/
│
├── websock_test.py          # Script principal
├── compress pdf_file.py     # Utilitário de compressão (standalone)
├── requirements.txt         # Dependências Python
├── .gitignore              # Arquivos ignorados pelo Git
│
├── instalar.bat            # Instalador automático
├── executar.bat            # Executor automático
│
├── venv/                   # Ambiente virtual (criado na instalação)
└── README.md              # Este arquivo
```

## ⚙️ Configurações

### Compressão de PDF
A compressão é acionada automaticamente quando:
- O arquivo é muito grande para o assinador (erro 1009)
- O usuário confirma a compressão via diálogo

Parâmetros de compressão (editáveis em `websock_test.py`):
- `image_quality`: 50 (1-100, menor = mais compressão)

### WebSocket
- **URL**: `wss://127.0.0.1:65156/signer/`
- **Tamanho máximo**: 100 MB
- **Timeout**: 60 segundos

## 🐛 Solução de Problemas

### Erro: "Ambiente virtual não encontrado"
Execute: `instalar.bat`

### Erro: "message too big"
O sistema perguntará automaticamente se deseja comprimir o PDF.

### Navegador não abre
Acesse manualmente: https://127.0.0.1:65156/

### Assinador não responde
1. Verifique se o Assinador SERPRO está em execução
2. Autorize o acesso no navegador
3. Verifique se a porta 65156 está disponível

## 📄 Licença

Este projeto foi desenvolvido para uso interno com o Assinador SERPRO.

## 👤 Autor

pbotafogo

---

**Nota**: Certifique-se de ter o Assinador SERPRO instalado e em execução antes de usar este sistema.
