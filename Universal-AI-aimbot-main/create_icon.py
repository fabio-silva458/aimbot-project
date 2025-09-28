#!/usr/bin/env python3
"""
Script para criar ícone do aplicativo
Gera um ícone simples usando PIL
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_icon():
    """Criar ícone do aplicativo"""
    try:
        # Tamanho do ícone (Windows usa 256x256)
        size = 256
        
        # Criar imagem
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Cores
        bg_color = (30, 30, 30, 255)  # Fundo escuro
        circle_color = (0, 150, 255, 255)  # Círculo azul
        crosshair_color = (255, 255, 255, 255)  # Crosshair branco
        text_color = (255, 255, 255, 255)  # Texto branco
        
        # Desenhar fundo circular
        margin = 20
        draw.ellipse([margin, margin, size-margin, size-margin], 
                    fill=bg_color, outline=circle_color, width=4)
        
        # Desenhar crosshair
        center = size // 2
        crosshair_size = 60
        
        # Linhas do crosshair
        draw.line([center-crosshair_size, center, center+crosshair_size, center], 
                 fill=crosshair_color, width=6)
        draw.line([center, center-crosshair_size, center, center+crosshair_size], 
                 fill=crosshair_color, width=6)
        
        # Círculo central
        dot_size = 8
        draw.ellipse([center-dot_size, center-dot_size, center+dot_size, center+dot_size], 
                    fill=crosshair_color)
        
        # Texto "AI"
        try:
            # Tentar usar fonte do sistema
            font = ImageFont.truetype("arial.ttf", 32)
        except:
            # Fallback para fonte padrão
            font = ImageFont.load_default()
        
        text = "AI"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        text_x = center - text_width // 2
        text_y = center + crosshair_size + 10
        
        draw.text((text_x, text_y), text, fill=text_color, font=font)
        
        # Salvar como ICO
        img.save('icon.ico', format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
        
        print("✅ Ícone criado com sucesso: icon.ico")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar ícone: {e}")
        return False

def create_png_icon():
    """Criar versão PNG do ícone"""
    try:
        # Tamanho do ícone
        size = 256
        
        # Criar imagem
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Cores
        bg_color = (30, 30, 30, 255)  # Fundo escuro
        circle_color = (0, 150, 255, 255)  # Círculo azul
        crosshair_color = (255, 255, 255, 255)  # Crosshair branco
        text_color = (255, 255, 255, 255)  # Texto branco
        
        # Desenhar fundo circular
        margin = 20
        draw.ellipse([margin, margin, size-margin, size-margin], 
                    fill=bg_color, outline=circle_color, width=4)
        
        # Desenhar crosshair
        center = size // 2
        crosshair_size = 60
        
        # Linhas do crosshair
        draw.line([center-crosshair_size, center, center+crosshair_size, center], 
                 fill=crosshair_color, width=6)
        draw.line([center, center-crosshair_size, center, center+crosshair_size], 
                 fill=crosshair_color, width=6)
        
        # Círculo central
        dot_size = 8
        draw.ellipse([center-dot_size, center-dot_size, center+dot_size, center+dot_size], 
                    fill=crosshair_color)
        
        # Texto "AI"
        try:
            font = ImageFont.truetype("arial.ttf", 32)
        except:
            font = ImageFont.load_default()
        
        text = "AI"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        text_x = center - text_width // 2
        text_y = center + crosshair_size + 10
        
        draw.text((text_x, text_y), text, fill=text_color, font=font)
        
        # Salvar como PNG
        img.save('icon.png', format='PNG')
        
        print("✅ Ícone PNG criado: icon.png")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar ícone PNG: {e}")
        return False

def main():
    """Função principal"""
    print("🎨 Criando ícone do aplicativo...")
    
    # Verificar se PIL está disponível
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("❌ PIL (Pillow) não encontrado. Instalando...")
        import subprocess
        import sys
        subprocess.run([sys.executable, "-m", "pip", "install", "Pillow"])
        from PIL import Image, ImageDraw, ImageFont
    
    # Criar ícones
    success1 = create_icon()
    success2 = create_png_icon()
    
    if success1 and success2:
        print("🎉 Ícones criados com sucesso!")
        print("📁 Arquivos gerados:")
        print("  • icon.ico - Ícone para Windows")
        print("  • icon.png - Ícone PNG")
    else:
        print("❌ Erro ao criar ícones")

if __name__ == "__main__":
    main()
