import sys
import time
import random
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth

# Garante que a saída do console no Windows não quebre com caracteres especiais/emojis
if hasattr(sys.stdout, 'reconfigure'):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Configurações
URL_POST = "https://www.instagram.com/p/DaA2d1BDrHt/?img_index=1"
XPATH_COMENTARIO = "/html/body/div/div/div/div/div/div/div/div/div/div/article/div/div/div/div/div/section/div/form/div/textarea"
TEXTO_COMENTARIO = "Vai Brasil"

def rodar_robo():
    with sync_playwright() as p:
        # Abre o navegador salvando a sessão na sua pasta
        browser = p.chromium.launch_persistent_context(
            user_data_dir="./perfil_instagram", 
            channel="chrome",  # Usa o Google Chrome oficial instalado na máquina
            headless=False,  # Abre o navegador visível na tela
            no_viewport=True,  # Permite que a janela use o tamanho total maximizado
            args=["--start-maximized"]
        )
        
        # Seleciona a aba ativa do navegador
        page = browser.pages[0]
        
        # Aplica a camuflagem anti-bot diretamente na página aberta
        Stealth().apply_stealth_sync(page)
        
        # 1. Acessa o post
        print("Acessando o Instagram...")
        page.goto(URL_POST)
        
        
        try:
            # 3. Espera o elemento do comentário aparecer na tela
            print("Procurando o campo de comentário...")
            
            campo_texto = None
            try:
                page.wait_for_selector("textarea", timeout=15000)
                campo_texto = page.locator("textarea").first
                print("Campo de comentário (textarea) encontrado.")
            except Exception:
                page.wait_for_selector(f"xpath={XPATH_COMENTARIO}", timeout=5000)
                campo_texto = page.locator(f"xpath={XPATH_COMENTARIO}")
                print("Campo de comentário encontrado via XPath.")
            
            # 4. Clica no campo de texto
            campo_texto.click()
            
            # 5. Preenche o comentário instantaneamente
            print(f"Preenchendo: '{TEXTO_COMENTARIO}'")
            campo_texto.fill(TEXTO_COMENTARIO)
            
            # 6. Envia o comentário apertando Enter
            print("Enviando comentário...")
            page.keyboard.press("Enter")
            
            # Espera 15 segundos após comentar para que você veja a ação finalizada antes de fechar
            time.sleep(15)
            print("Sucesso! Comentário realizado.")
            
        except Exception as e:
            print(f"\n❌ Erro: Não foi possível comentar. Detalhes: {e}")
            print("Dica: O Instagram muda a estrutura da página frequentemente. Se o erro persistir, o XPath mudou.")
            
        finally:
            browser.close()

if __name__ == "__main__":
    rodar_robo()
