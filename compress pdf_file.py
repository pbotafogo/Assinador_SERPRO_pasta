import fitz  # PyMuPDF
import io
from PIL import Image
import os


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
            output_pdf_path = f"{base_name}_compressed.pdf"
        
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
        original_size = os.path.getsize(input_pdf_path) / (1024 * 1024)
        compressed_size = os.path.getsize(output_pdf_path) / (1024 * 1024)
        reduction = ((original_size - compressed_size) / original_size) * 100
        
        print(f"Compressão concluída:")
        print(f"  Tamanho original: {original_size:.2f} MB")
        print(f"  Tamanho comprimido: {compressed_size:.2f} MB")
        print(f"  Redução: {reduction:.1f}%")
        
        return output_pdf_path
        
    except Exception as e:
        print(f"Erro ao comprimir PDF: {e}")
        return None


if __name__ == "__main__":
    # Exemplo de uso
    input_pdf = "teste.pdf"
    
    if os.path.exists(input_pdf):
        output_pdf = compress_pdf(input_pdf)
        if output_pdf:
            print(f"\nArquivo salvo: {output_pdf}")
    else:
        print(f"Arquivo '{input_pdf}' não encontrado")
