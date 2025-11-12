import asyncio
import websockets
import base64
import os
import ssl
import json
import tkinter as tk
from tkinter import filedialog, messagebox
import webbrowser
from pathlib import Path
import time
import fitz  # PyMuPDF
import io
from PIL import Image

        
def pdf_to_base64(pdf_path):
    """Converte um arquivo PDF para string base64"""
    if not os.path.isfile(pdf_path):
        print(f"Arquivo não encontrado: {pdf_path}")
        return None
    
    try:
        with open(pdf_path, "rb") as pdf_file:
            pdf_bytes = pdf_file.read()
            base64_bytes = base64.b64encode(pdf_bytes)
            base64_string = base64_bytes.decode("utf-8")
        return base64_string
    except Exception as e:
        print(f"Erro ao converter PDF para base64: {e}")
        return None


def base64_to_pdf(base64_string, output_pdf_path):
    """Decodifica uma string base64 e salva como arquivo PDF"""
    try:
        pdf_bytes = base64.b64decode(base64_string)
        with open(output_pdf_path, "wb") as pdf_file:
            pdf_file.write(pdf_bytes)
        print(f"Arquivo salvo: {output_pdf_path}")
        return True
    except Exception as e:
        print(f"Erro ao salvar PDF: {e}")
        return False


async def send_sign_request(base64_string, pdf_name):
    """Envia requisição de assinatura via WebSocket"""
    uri = "wss://127.0.0.1:65156/signer/"
    
    # Cria um contexto SSL que ignora a verificação de certificado
    ssl_context = ssl._create_unverified_context()
    
    # Configurações para permitir mensagens grandes
    # Aumenta o limite de tamanho da mensagem para 100MB
    max_size = 100 * 1024 * 1024  # 100 MB em bytes
    
    try:
        print(f"  Conectando ao assinador...")
        async with websockets.connect(
            uri, 
            ssl=ssl_context,
            max_size=max_size,
            ping_timeout=60,
            close_timeout=60
        ) as websocket:
            # Cria a mensagem a ser enviada
            message = {
                "command": "sign",
                "type": "pdf",
                "inputData": base64_string
            }
            
            # Converte a mensagem em JSON
            message_json = json.dumps(message)
            
            # Calcula tamanho da mensagem em MB
            msg_size_mb = len(message_json) / (1024 * 1024)
            print(f"  Tamanho da mensagem: {msg_size_mb:.2f} MB")
            
            # Envia a mensagem
            print(f"  Enviando documento para assinatura...")
            await websocket.send(message_json)
            
            # Recebe a resposta
            print(f"  Aguardando assinatura...")
            response = await websocket.recv()
            response_data = json.loads(response)
            
            print(f"  ✓ Documento '{pdf_name}' assinado com sucesso")
            return response_data
    except websockets.exceptions.ConnectionClosedError as e:
        if "1009" in str(e):
            print(f"  ✗ Arquivo '{pdf_name}' muito grande para o assinador")
            print(f"     Tente comprimir o PDF antes de assinar")
        else:
            print(f"  ✗ Conexão fechada ao assinar '{pdf_name}': {e}")
        return None
    except Exception as e:
        print(f"  ✗ Erro ao assinar '{pdf_name}': {e}")
        return None


def authorize_signer():
    """Abre o navegador para autorização do assinador"""
    url = "https://127.0.0.1:65156/"
    print(f"\nAbrindo navegador para autorização do assinador...")
    print(f"URL: {url}")
    
    # Abre o navegador
    try:
        webbrowser.open(url, new=2)  # new=2 abre em nova aba
        time.sleep(2)  # Aguarda o navegador abrir
    except Exception as e:
        print(f"Erro ao abrir navegador: {e}")
    
    # Aguarda o usuário autorizar
    messagebox.showinfo(
        "Autorização do Assinador",
        "O navegador foi aberto para autorização do assinador.\n\n"
        f"URL: {url}\n\n"
        "Por favor, autorize o acesso ao assinador no navegador.\n"
        "Após autorizar, clique em OK para continuar."
    )


def select_folder():
    """Abre diálogo para seleção de pasta"""
    root = tk.Tk()
    root.withdraw()  # Esconde a janela principal do Tkinter
    
    folder_path = filedialog.askdirectory(
        title="Selecione a pasta contendo os arquivos PDF"
    )
    
    root.destroy()
    return folder_path


def get_pdf_files(folder_path):
    """Retorna lista de arquivos PDF na pasta"""
    pdf_files = []
    for file in os.listdir(folder_path):
        if file.lower().endswith('.pdf'):
            pdf_files.append(os.path.join(folder_path, file))
    return pdf_files


def get_file_size_mb(file_path):
    """Retorna o tamanho do arquivo em MB"""
    size_bytes = os.path.getsize(file_path)
    size_mb = size_bytes / (1024 * 1024)
    return size_mb


def compress_pdf(input_pdf_path, output_pdf_path=None, image_quality=50):
    """
    Comprime um arquivo PDF reduzindo a qualidade das imagens.
    
    Args:
        input_pdf_path: Caminho do PDF original
        output_pdf_path: Caminho do PDF comprimido (opcional)
        image_quality: Qualidade das imagens (1-100, padrão 50)
    
    Returns:
        str: Caminho do arquivo comprimido ou None em caso de erro
    """
    try:
        # Se não especificar output, cria nome automático
        if output_pdf_path is None:
            base_name = os.path.splitext(input_pdf_path)[0]
            output_pdf_path = f"{base_name}_TEMP_compressed.pdf"
        
        print(f"  Comprimindo PDF...")
        
        # Abre o PDF de entrada
        pdf_document = fitz.open(input_pdf_path)
        
        # Percorre cada página
        for page_num in range(len(pdf_document)):
            page = pdf_document.load_page(page_num)
            images = page.get_images(full=True)
            
            # Comprime cada imagem da página
            for img_index, img in enumerate(images):
                xref = img[0]
                base_image = pdf_document.extract_image(xref)
                image_bytes = base_image["image"]
                
                # Abre a imagem com PIL
                image = Image.open(io.BytesIO(image_bytes))
                
                # Comprime a imagem
                img_buffer = io.BytesIO()
                image.save(img_buffer, format='JPEG', quality=image_quality)
                img_buffer.seek(0)
                
                # Atualiza o PDF com a imagem comprimida
                new_image_bytes = img_buffer.read()
                pdf_document._updateObject(xref, new_image_bytes)
        
        # Salva o PDF comprimido
        pdf_document.save(output_pdf_path, garbage=4, deflate=True)
        pdf_document.close()
        
        # Calcula redução de tamanho
        original_size = get_file_size_mb(input_pdf_path)
        compressed_size = get_file_size_mb(output_pdf_path)
        reduction = ((original_size - compressed_size) / original_size) * 100
        
        print(f"  Compressão concluída:")
        print(f"    Original: {original_size:.2f} MB")
        print(f"    Comprimido: {compressed_size:.2f} MB")
        print(f"    Redução: {reduction:.1f}%")
        
        return output_pdf_path
        
    except Exception as e:
        print(f"  ✗ Erro ao comprimir PDF: {e}")
        return None


async def process_pdf(pdf_path, output_folder, retry_compressed=False):
    """Processa um arquivo PDF: converte, assina e salva"""
    pdf_name = os.path.basename(pdf_path)
    file_size = get_file_size_mb(pdf_path)
    print(f"Processando: {pdf_name} ({file_size:.2f} MB)")
    
    # Alerta para arquivos muito grandes
    if file_size > 10 and not retry_compressed:
        print(f"  ⚠ Arquivo grande - pode levar mais tempo...")
    
    # Converte PDF para base64
    base64_string = pdf_to_base64(pdf_path)
    if not base64_string:
        print(f"  ✗ Erro ao converter {pdf_name}")
        return False
    
    # Envia para assinatura (O assinador solicitará a senha aqui)
    response = await send_sign_request(base64_string, pdf_name)
    
    # Se falhou por tamanho e ainda não tentou comprimir
    if not response and not retry_compressed:
        # Pergunta se deseja comprimir
        root = tk.Tk()
        root.withdraw()
        
        result = messagebox.askyesno(
            "Arquivo muito grande",
            f"O arquivo '{pdf_name}' é muito grande para o assinador.\n\n"
            f"Tamanho: {file_size:.2f} MB\n\n"
            "Deseja comprimir o arquivo e tentar novamente?"
        )
        root.destroy()
        
        if result:
            # Comprime o arquivo
            compressed_path = compress_pdf(pdf_path)
            if compressed_path:
                # Tenta novamente com o arquivo comprimido
                print(f"  Tentando novamente com arquivo comprimido...")
                success = await process_pdf(
                    compressed_path, 
                    output_folder, 
                    retry_compressed=True
                )
                
                # Remove arquivo temporário comprimido
                try:
                    os.remove(compressed_path)
                except:
                    pass
                
                return success
            else:
                print(f"  ✗ Falha na compressão")
                return False
        else:
            print(f"  ✗ Compressão cancelada pelo usuário")
            return False
    
    if not response:
        print(f"  ✗ Erro ao assinar {pdf_name}")
        return False
    
    # Verifica se há assinatura na resposta
    if "signature" not in response:
        print(f"  ✗ Resposta não contém assinatura para {pdf_name}")
        print(f"  Resposta recebida: {response}")
        return False
    
    # Salva o PDF assinado
    file_name = os.path.splitext(pdf_name)[0]
    # Remove sufixo _TEMP_compressed se existir
    file_name = file_name.replace("_TEMP_compressed", "")
    file_ext = os.path.splitext(pdf_name)[1]
    output_path = os.path.join(
        output_folder, f"{file_name}-ASSINADO{file_ext}"
    )
    
    success = base64_to_pdf(response["signature"], output_path)
    return success


async def process_all_pdfs(pdf_files, output_folder):
    """Processa todos os PDFs da lista"""
    total = len(pdf_files)
    success_count = 0
    
    for i, pdf_path in enumerate(pdf_files, 1):
        print(f"\n[{i}/{total}] ", end="")
        if await process_pdf(pdf_path, output_folder):
            success_count += 1
        print()  # Linha em branco após cada processamento
    
    return success_count


def main():
    """Função principal"""
    print("=" * 60)
    print("ASSINADOR DE PDFs - SERPRO")
    print("=" * 60)
    
    # Seleciona a pasta
    folder_path = select_folder()
    if not folder_path:
        print("Nenhuma pasta selecionada. Encerrando...")
        return
    
    print(f"\nPasta selecionada: {folder_path}")
    
    # Lista os PDFs
    pdf_files = get_pdf_files(folder_path)
    if not pdf_files:
        print("\nNenhum arquivo PDF encontrado na pasta.")
        messagebox.showwarning("Aviso", "Nenhum arquivo PDF encontrado na pasta selecionada.")
        return
    
    print(f"\nArquivos PDF encontrados: {len(pdf_files)}")
    total_size = 0
    for pdf in pdf_files:
        size_mb = get_file_size_mb(pdf)
        total_size += size_mb
        print(f"  - {os.path.basename(pdf)} ({size_mb:.2f} MB)")
    print(f"\nTamanho total: {total_size:.2f} MB")
    
    # Autoriza o assinador
    authorize_signer()
    
    # Cria pasta de saída
    output_folder = os.path.join(folder_path, "PDFs_Assinados")
    os.makedirs(output_folder, exist_ok=True)
    print(f"\nPasta de saída: {output_folder}")
    
    # Processa todos os PDFs
    print("\n" + "=" * 60)
    print("INICIANDO PROCESSAMENTO")
    print("=" * 60)
    
    success_count = asyncio.get_event_loop().run_until_complete(
        process_all_pdfs(pdf_files, output_folder)
    )
    
    # Resultado final
    print("\n" + "=" * 60)
    print("PROCESSAMENTO CONCLUÍDO")
    print("=" * 60)
    print(f"Total de arquivos: {len(pdf_files)}")
    print(f"Assinados com sucesso: {success_count}")
    print(f"Falhas: {len(pdf_files) - success_count}")
    print(f"\nArquivos salvos em: {output_folder}")
    
    messagebox.showinfo(
        "Processamento Concluído",
        f"Processamento finalizado!\n\n"
        f"Total: {len(pdf_files)} arquivo(s)\n"
        f"Sucesso: {success_count}\n"
        f"Falhas: {len(pdf_files) - success_count}\n\n"
        f"Arquivos salvos em:\n{output_folder}"
    )


if __name__ == "__main__":
    main()
