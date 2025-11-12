# Estrutura do Projeto - Assinador SERPRO

## 📁 Arquivos Principais

### Scripts Python
- **websock_test.py** - Script principal do assinador (USAR ESTE)
- **compress pdf_file.py** - Utilitário standalone de compressão (opcional)

### Arquivos Executáveis
- **instalar.bat** - Instalador automático (executar primeiro)
- **executar.bat** - Executor do programa (duplo clique para usar)

### Configuração
- **requirements.txt** - Dependências do projeto
- **.gitignore** - Arquivos ignorados pelo Git
- **README.md** - Documentação completa

### Ambiente Virtual
- **venv/** - Ambiente virtual Python (criado automaticamente)

## 🎯 Ordem de Uso

1. **Primeira vez:**
   ```
   Duplo clique em: instalar.bat
   ```

2. **Sempre que for usar:**
   ```
   Duplo clique em: executar.bat
   ```

## 📝 Notas

- O arquivo `teste.pdf` é mantido para testes
- `compress pdf_file.py` pode ser usado separadamente se necessário
- Arquivos temporários serão automaticamente ignorados pelo Git

## 🚀 Início Rápido

1. Certifique-se que o Assinador SERPRO está rodando
2. Execute `instalar.bat` (apenas na primeira vez)
3. Execute `executar.bat` para usar o programa
4. Selecione a pasta com os PDFs
5. Autorize o assinador no navegador
6. Aguarde o processamento

## ✅ Arquivos Organizados

Os seguintes arquivos/pastas foram removidos:
- ❌ teste.py (não utilizado)
- ❌ teste.txt (não utilizado)
- ❌ .mypy_cache/ (cache desnecessário)

Arquivos mantidos:
- ✅ teste.pdf (para testes)
- ✅ compress pdf_file.py (utilitário standalone)
