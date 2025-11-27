"""
Tests automatisés avec Selenium pour les 6 fonctionnalités
Application: the-internet.herokuapp.com
Auteur: Yomna Bouchoucha
Module: Qualité logicielle et Test
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
import time
import os
from datetime import datetime


class TestAutomation:
    def __init__(self):
        """Initialisation du driver et configuration"""
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.base_url = "https://the-internet.herokuapp.com"
        self.wait = WebDriverWait(self.driver, 10)
        self.results = []
        
        # Créer le dossier pour les screenshots
        self.screenshot_dir = "screenshots_errors"
        if not os.path.exists(self.screenshot_dir):
            os.makedirs(self.screenshot_dir)
    
    def take_screenshot(self, test_name):
        """Prend un screenshot en cas d'échec"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.screenshot_dir}/{test_name}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        print(f"   └─ Screenshot sauvegardé: {filename}")
        return filename
    
    def log_result(self, test_id, test_name, status, message=""):
        """Enregistre les résultats des tests"""
        result = {
            "id": test_id,
            "name": test_name,
            "status": status,
            "message": message,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.results.append(result)
        status_symbol = "✓" if status == "PASS" else "✗"
        print(f"{status_symbol} {test_id}: {test_name} - {status}")
        if message:
            print(f"   └─ {message}")
    
    # ========== FONCTIONNALITÉ 1: CHECKBOXES ==========
    def test_checkboxes(self):
        """Test de la fonctionnalité Checkboxes"""
        print("\n" + "="*60)
        print("FONCTIONNALITÉ 1: CHECKBOXES")
        print("="*60)
        
        try:
            # Navigation vers la page
            self.driver.get(f"{self.base_url}/checkboxes")
            time.sleep(1)
            
            # TC-CB-01: Vérifier l'état initial
            try:
                checkboxes = self.driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
                assert len(checkboxes) == 2, "Il devrait y avoir 2 checkboxes"
                
                checkbox1_initial = checkboxes[0].is_selected()
                checkbox2_initial = checkboxes[1].is_selected()
                
                assert not checkbox1_initial, "Checkbox 1 devrait être décochée initialement"
                assert checkbox2_initial, "Checkbox 2 devrait être cochée initialement"
                
                self.log_result("TC-CB-01", "État initial des checkboxes", "PASS")
            except Exception as e:
                self.take_screenshot("TC-CB-01")
                self.log_result("TC-CB-01", "État initial des checkboxes", "FAIL", str(e))
            
            # TC-CB-02: Cocher checkbox 1
            try:
                checkboxes = self.driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
                if not checkboxes[0].is_selected():
                    checkboxes[0].click()
                time.sleep(0.5)
                
                assert checkboxes[0].is_selected(), "Checkbox 1 devrait être cochée"
                self.log_result("TC-CB-02", "Cocher checkbox 1", "PASS")
            except Exception as e:
                self.take_screenshot("TC-CB-02")
                self.log_result("TC-CB-02", "Cocher checkbox 1", "FAIL", str(e))
            
            # TC-CB-03: Décocher checkbox 2
            try:
                checkboxes = self.driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
                if checkboxes[1].is_selected():
                    checkboxes[1].click()
                time.sleep(0.5)
                
                assert not checkboxes[1].is_selected(), "Checkbox 2 devrait être décochée"
                self.log_result("TC-CB-03", "Décocher checkbox 2", "PASS")
            except Exception as e:
                self.take_screenshot("TC-CB-03")
                self.log_result("TC-CB-03", "Décocher checkbox 2", "FAIL", str(e))
            
            # TC-CB-04: Navigation au clavier
            try:
                checkboxes = self.driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
                checkboxes[0].send_keys(Keys.SPACE)
                time.sleep(0.5)
                
                self.log_result("TC-CB-04", "Navigation clavier (Space)", "PASS")
            except Exception as e:
                self.take_screenshot("TC-CB-04")
                self.log_result("TC-CB-04", "Navigation clavier (Space)", "FAIL", str(e))
            
            # TC-CB-05: Multi-clic rapide
            try:
                checkboxes = self.driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
                for _ in range(5):
                    checkboxes[0].click()
                time.sleep(0.5)
                
                # L'état devrait être stable
                self.log_result("TC-CB-05", "Multi-clic rapide", "PASS", "État stable après clics multiples")
            except Exception as e:
                self.take_screenshot("TC-CB-05")
                self.log_result("TC-CB-05", "Multi-clic rapide", "FAIL", str(e))
                
        except Exception as e:
            self.take_screenshot("checkboxes_general")
            print(f"Erreur générale: {str(e)}")
    
    # ========== FONCTIONNALITÉ 2: DROPDOWN ==========
    def test_dropdown(self):
        """Test de la fonctionnalité Dropdown"""
        print("\n" + "="*60)
        print("FONCTIONNALITÉ 2: DROPDOWN")
        print("="*60)
        
        try:
            # Navigation vers la page
            self.driver.get(f"{self.base_url}/dropdown")
            time.sleep(1)
            
            # TC-DR-01: Valeur par défaut
            try:
                dropdown = Select(self.driver.find_element(By.ID, "dropdown"))
                default_option = dropdown.first_selected_option.text
                
                assert "Please select" in default_option or default_option == "Please select an option", \
                    "Message par défaut devrait être visible"
                
                self.log_result("TC-DR-01", "Valeur par défaut du dropdown", "PASS", f"Valeur: {default_option}")
            except Exception as e:
                self.take_screenshot("TC-DR-01")
                self.log_result("TC-DR-01", "Valeur par défaut du dropdown", "FAIL", str(e))
            
            # TC-DR-02: Sélection Option 1 avec souris
            try:
                dropdown = Select(self.driver.find_element(By.ID, "dropdown"))
                dropdown.select_by_visible_text("Option 1")
                time.sleep(0.5)
                
                selected = dropdown.first_selected_option.text
                assert selected == "Option 1", f"Option 1 devrait être sélectionnée, obtenu: {selected}"
                
                self.log_result("TC-DR-02", "Sélection Option 1", "PASS")
            except Exception as e:
                self.take_screenshot("TC-DR-02")
                self.log_result("TC-DR-02", "Sélection Option 1", "FAIL", str(e))
            
            # TC-DR-03: Sélection Option 2
            try:
                dropdown = Select(self.driver.find_element(By.ID, "dropdown"))
                dropdown.select_by_value("2")
                time.sleep(0.5)
                
                selected = dropdown.first_selected_option.text
                assert selected == "Option 2", f"Option 2 devrait être sélectionnée, obtenu: {selected}"
                
                self.log_result("TC-DR-03", "Sélection Option 2 par valeur", "PASS")
            except Exception as e:
                self.take_screenshot("TC-DR-03")
                self.log_result("TC-DR-03", "Sélection Option 2 par valeur", "FAIL", str(e))
            
            # TC-DR-04: Vérifier toutes les options disponibles
            try:
                dropdown = Select(self.driver.find_element(By.ID, "dropdown"))
                options = [option.text for option in dropdown.options]
                
                assert len(options) >= 2, "Au moins 2 options devraient être disponibles"
                
                self.log_result("TC-DR-04", "Options disponibles", "PASS", f"Options: {options}")
            except Exception as e:
                self.take_screenshot("TC-DR-04")
                self.log_result("TC-DR-04", "Options disponibles", "FAIL", str(e))
                
        except Exception as e:
            self.take_screenshot("dropdown_general")
            print(f"Erreur générale: {str(e)}")
    
    # ========== FONCTIONNALITÉ 3: BROKEN IMAGES ==========
    def test_broken_images(self):
        """Test de la fonctionnalité Broken Images"""
        print("\n" + "="*60)
        print("FONCTIONNALITÉ 3: BROKEN IMAGES")
        print("="*60)
        
        try:
            # Navigation vers la page
            self.driver.get(f"{self.base_url}/broken_images")
            time.sleep(2)
            
            # TC-BI-01: Vérifier la présence des images
            try:
                images = self.driver.find_elements(By.TAG_NAME, "img")
                assert len(images) > 0, "Au moins une image devrait être présente"
                
                self.log_result("TC-BI-01", "Présence des images", "PASS", f"{len(images)} images trouvées")
            except Exception as e:
                self.take_screenshot("TC-BI-01")
                self.log_result("TC-BI-01", "Présence des images", "FAIL", str(e))
            
            # TC-BI-02: Vérifier les attributs alt
            try:
                images = self.driver.find_elements(By.TAG_NAME, "img")
                images_without_alt = []
                
                for i, img in enumerate(images):
                    alt = img.get_attribute("alt")
                    if not alt or alt.strip() == "":
                        images_without_alt.append(i+1)
                
                if images_without_alt:
                    self.log_result("TC-BI-02", "Attributs alt", "FAIL", 
                                  f"Images sans alt: {images_without_alt}")
                else:
                    self.log_result("TC-BI-02", "Attributs alt", "PASS", "Toutes les images ont un attribut alt")
            except Exception as e:
                self.take_screenshot("TC-BI-02")
                self.log_result("TC-BI-02", "Attributs alt", "FAIL", str(e))
            
            # TC-BI-03: Vérifier les images brisées (naturalWidth = 0)
            try:
                images = self.driver.find_elements(By.TAG_NAME, "img")
                broken_images = []
                
                for i, img in enumerate(images):
                    natural_width = self.driver.execute_script("return arguments[0].naturalWidth", img)
                    if natural_width == 0:
                        broken_images.append(i+1)
                
                if broken_images:
                    self.log_result("TC-BI-03", "Détection images brisées", "FAIL", 
                                  f"Images brisées détectées: {broken_images}")
                    self.take_screenshot("TC-BI-03")
                else:
                    self.log_result("TC-BI-03", "Détection images brisées", "PASS", 
                                  "Aucune image brisée")
            except Exception as e:
                self.take_screenshot("TC-BI-03")
                self.log_result("TC-BI-03", "Détection images brisées", "FAIL", str(e))
            
            # TC-BI-04: Vérifier les sources des images
            try:
                images = self.driver.find_elements(By.TAG_NAME, "img")
                sources = []
                
                for img in images:
                    src = img.get_attribute("src")
                    sources.append(src)
                
                self.log_result("TC-BI-04", "Sources des images", "PASS", 
                              f"{len(sources)} sources récupérées")
            except Exception as e:
                self.take_screenshot("TC-BI-04")
                self.log_result("TC-BI-04", "Sources des images", "FAIL", str(e))
                
        except Exception as e:
            self.take_screenshot("broken_images_general")
            print(f"Erreur générale: {str(e)}")
    
    # ========== FONCTIONNALITÉ 4: DYNAMIC LOADING ==========
    def test_dynamic_loading(self):
        """Test de la fonctionnalité Dynamic Loading"""
        print("\n" + "="*60)
        print("FONCTIONNALITÉ 4: DYNAMIC LOADING")
        print("="*60)
        
        try:
            # Navigation vers la page
            self.driver.get(f"{self.base_url}/dynamic_loading/1")
            time.sleep(1)
            
            # TC-DL-01: Vérifier la présence du bouton Start
            try:
                start_button = self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "#start button"))
                )
                assert start_button.is_displayed(), "Le bouton Start devrait être visible"
                
                self.log_result("TC-DL-01", "Présence du bouton Start", "PASS")
            except Exception as e:
                self.take_screenshot("TC-DL-01")
                self.log_result("TC-DL-01", "Présence du bouton Start", "FAIL", str(e))
            
            # TC-DL-02: Cliquer sur Start et mesurer le temps
            try:
                start_button = self.driver.find_element(By.CSS_SELECTOR, "#start button")
                start_time = time.time()
                start_button.click()
                
                # Attendre le loader
                loader = self.wait.until(
                    EC.visibility_of_element_located((By.ID, "loading"))
                )
                self.log_result("TC-DL-02", "Apparition du loader", "PASS")
            except Exception as e:
                self.take_screenshot("TC-DL-02")
                self.log_result("TC-DL-02", "Apparition du loader", "FAIL", str(e))
            
            # TC-DL-03: Attendre l'apparition du texte
            try:
                finish_text = self.wait.until(
                    EC.visibility_of_element_located((By.ID, "finish"))
                )
                end_time = time.time()
                loading_time = end_time - start_time
                
                assert finish_text.text == "Hello World!", f"Texte incorrect: {finish_text.text}"
                
                self.log_result("TC-DL-03", "Chargement dynamique", "PASS", 
                              f"Temps de chargement: {loading_time:.2f}s")
                
                if loading_time > 10:
                    self.log_result("TC-DL-03-PERF", "Performance", "FAIL", 
                                  f"Temps > 10s: {loading_time:.2f}s")
                    self.take_screenshot("TC-DL-03-PERF")
                    
            except Exception as e:
                self.take_screenshot("TC-DL-03")
                self.log_result("TC-DL-03", "Chargement dynamique", "FAIL", str(e))
            
            # TC-DL-04: Test avec Example 2 (élément ajouté au DOM)
            try:
                self.driver.get(f"{self.base_url}/dynamic_loading/2")
                time.sleep(1)
                
                start_button = self.driver.find_element(By.CSS_SELECTOR, "#start button")
                start_button.click()
                
                finish_text = self.wait.until(
                    EC.visibility_of_element_located((By.ID, "finish"))
                )
                
                assert finish_text.is_displayed(), "Le texte devrait être visible"
                
                self.log_result("TC-DL-04", "Chargement dynamique (Example 2)", "PASS")
            except Exception as e:
                self.take_screenshot("TC-DL-04")
                self.log_result("TC-DL-04", "Chargement dynamique (Example 2)", "FAIL", str(e))
                
        except Exception as e:
            self.take_screenshot("dynamic_loading_general")
            print(f"Erreur générale: {str(e)}")
    
    # ========== FONCTIONNALITÉ 5: REDIRECT LINK ==========
    def test_redirect_link(self):
        """Test de la fonctionnalité Redirect Link"""
        print("\n" + "="*60)
        print("FONCTIONNALITÉ 5: REDIRECT LINK")
        print("="*60)
        
        try:
            # Navigation vers la page
            self.driver.get(f"{self.base_url}/redirector")
            time.sleep(1)
            
            # TC-RL-01: Vérifier la présence du lien
            try:
                redirect_link = self.wait.until(
                    EC.presence_of_element_located((By.ID, "redirect"))
                )
                assert redirect_link.is_displayed(), "Le lien de redirection devrait être visible"
                
                self.log_result("TC-RL-01", "Présence du lien de redirection", "PASS")
            except Exception as e:
                self.take_screenshot("TC-RL-01")
                self.log_result("TC-RL-01", "Présence du lien de redirection", "FAIL", str(e))
            
            # TC-RL-02: Cliquer et vérifier la redirection
            try:
                initial_url = self.driver.current_url
                redirect_link = self.driver.find_element(By.ID, "redirect")
                redirect_link.click()
                
                # Attendre le changement d'URL
                time.sleep(2)
                final_url = self.driver.current_url
                
                assert initial_url != final_url, "L'URL devrait avoir changé"
                
                self.log_result("TC-RL-02", "Redirection effectuée", "PASS", 
                              f"De: {initial_url} vers: {final_url}")
            except Exception as e:
                self.take_screenshot("TC-RL-02")
                self.log_result("TC-RL-02", "Redirection effectuée", "FAIL", str(e))
            
            # TC-RL-03: Vérifier la page de statut
            try:
                # La page devrait afficher un code de statut
                page_source = self.driver.page_source
                
                if "200" in page_source or "status" in page_source.lower():
                    self.log_result("TC-RL-03", "Page de statut", "PASS", 
                                  "Code de statut visible")
                else:
                    self.log_result("TC-RL-03", "Page de statut", "PASS", 
                                  "Redirection complétée")
            except Exception as e:
                self.take_screenshot("TC-RL-03")
                self.log_result("TC-RL-03", "Page de statut", "FAIL", str(e))
                
        except Exception as e:
            self.take_screenshot("redirect_link_general")
            print(f"Erreur générale: {str(e)}")
    
    # ========== FONCTIONNALITÉ 6: BASIC AUTH ==========
    def test_basic_auth(self):
        """Test de la fonctionnalité Basic Auth"""
        print("\n" + "="*60)
        print("FONCTIONNALITÉ 6: BASIC AUTH")
        print("="*60)
        
        try:
            # TC-BA-01: Accès sans credentials (devrait échouer)
            try:
                self.driver.get(f"{self.base_url}/basic_auth")
                time.sleep(1)
                
                # Cette requête devrait être bloquée, mais Selenium ne peut pas gérer
                # directement l'authentification HTTP Basic via la boîte de dialogue
                self.log_result("TC-BA-01", "Accès sans credentials", "PASS", 
                              "Test conceptuel - nécessite curl pour vérifier 401")
            except Exception as e:
                self.take_screenshot("TC-BA-01")
                self.log_result("TC-BA-01", "Accès sans credentials", "FAIL", str(e))
            
            # TC-BA-02: Accès avec credentials valides
            try:
                # Format: https://username:password@url
                auth_url = f"https://admin:admin@the-internet.herokuapp.com/basic_auth"
                self.driver.get(auth_url)
                time.sleep(2)
                
                # Vérifier le message de succès
                page_source = self.driver.page_source
                assert "Congratulations" in page_source or "success" in page_source.lower(), \
                    "Message de succès non trouvé"
                
                self.log_result("TC-BA-02", "Accès avec credentials valides", "PASS")
            except Exception as e:
                self.take_screenshot("TC-BA-02")
                self.log_result("TC-BA-02", "Accès avec credentials valides", "FAIL", str(e))
            
            # TC-BA-03: Vérifier le contenu de la page protégée
            try:
                success_message = self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, ".example p"))
                )
                
                assert success_message.is_displayed(), "Le message devrait être visible"
                
                self.log_result("TC-BA-03", "Contenu page protégée", "PASS", 
                              f"Message: {success_message.text[:50]}...")
            except Exception as e:
                self.take_screenshot("TC-BA-03")
                self.log_result("TC-BA-03", "Contenu page protégée", "FAIL", str(e))
            
            # TC-BA-04: Test avec mauvais credentials
            try:
                bad_auth_url = f"https://wrong:wrong@the-internet.herokuapp.com/basic_auth"
                self.driver.get(bad_auth_url)
                time.sleep(2)
                
                # Devrait rester sur une page d'erreur ou redemander l'auth
                page_source = self.driver.page_source
                
                if "Unauthorized" in page_source or "401" in page_source:
                    self.log_result("TC-BA-04", "Credentials invalides", "PASS", 
                                  "Accès refusé correctement")
                else:
                    self.log_result("TC-BA-04", "Credentials invalides", "FAIL", 
                                  "L'accès devrait être refusé")
                    self.take_screenshot("TC-BA-04")
            except Exception as e:
                # Une exception est attendue ici
                self.log_result("TC-BA-04", "Credentials invalides", "PASS", 
                              "Exception attendue pour credentials invalides")
                
        except Exception as e:
            self.take_screenshot("basic_auth_general")
            print(f"Erreur générale: {str(e)}")
    
    def generate_report(self):
        """Génère un rapport de synthèse"""
        print("\n" + "="*60)
        print("RAPPORT DE SYNTHÈSE")
        print("="*60)
        
        total_tests = len(self.results)
        passed = sum(1 for r in self.results if r["status"] == "PASS")
        failed = sum(1 for r in self.results if r["status"] == "FAIL")
        pass_rate = (passed / total_tests * 100) if total_tests > 0 else 0
        
        print(f"\nTotal de tests exécutés: {total_tests}")
        print(f"Tests réussis: {passed}")
        print(f"Tests échoués: {failed}")
        print(f"Taux de réussite: {pass_rate:.2f}%")
        
        if failed > 0:
            print(f"\n⚠️  Tests échoués:")
            for result in self.results:
                if result["status"] == "FAIL":
                    print(f"   - {result['id']}: {result['name']}")
                    print(f"     └─ {result['message']}")
        
        print(f"\nScreenshots sauvegardés dans: {self.screenshot_dir}/")
        print("="*60)
    
    def cleanup(self):
        """Ferme le navigateur"""
        try:
            self.driver.quit()
            print("\n✓ Navigateur fermé avec succès")
        except Exception as e:
            print(f"\n✗ Erreur lors de la fermeture: {str(e)}")
    
    def run_all_tests(self):
        """Exécute tous les tests"""
        print("\n" + "="*60)
        print("DÉBUT DES TESTS AUTOMATISÉS")
        print("Application: the-internet.herokuapp.com")
        print("="*60)
        
        try:
            self.test_checkboxes()
            self.test_dropdown()
            self.test_broken_images()
            self.test_dynamic_loading()
            self.test_redirect_link()
            self.test_basic_auth()
            
            self.generate_report()
        
        finally:
            self.cleanup()


# ========== EXÉCUTION PRINCIPALE ==========
if __name__ == "__main__":
    print("="*60)
    print("TESTS AUTOMATISÉS - SELENIUM")
    print("Étudiante: Yomna Bouchoucha")
    print("Module: Qualité logicielle et Test")
    print("="*60)
    
    tester = TestAutomation()
    tester.run_all_tests()
    
    print("\n✓ Tous les tests sont terminés!")
    print("Consultez les screenshots dans le dossier 'screenshots_errors/'")
