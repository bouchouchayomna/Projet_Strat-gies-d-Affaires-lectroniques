"""
Test Automatisé - Switch Window Example
Site: Rahul Shetty Academy - AutomationPractice
Fonctionnalité: Tester l'ouverture et la gestion de nouvelles fenêtres
Auteur: [Votre Nom]
Date: 24/11/2025
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchWindowException
import time
from datetime import datetime

class TestSwitchWindow:
    def __init__(self):
        """Initialisation du driver et configuration"""
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        self.wait = WebDriverWait(self.driver, 15)
        self.base_url = "https://rahulshettyacademy.com/AutomationPractice/"
        self.results = []
        
    def log_result(self, test_id, description, status, details=""):
        """Enregistrer les résultats de test"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        result = {
            "ID": test_id,
            "Description": description,
            "Status": status,
            "Details": details,
            "Timestamp": timestamp
        }
        self.results.append(result)
        status_symbol = "✓" if status == "PASS" else "✗"
        print(f"[{timestamp}] {status_symbol} {test_id}: {description} - {status}")
        if details:
            print(f"    Details: {details}")
    
    def setup(self):
        """Configuration initiale - Navigation vers la page"""
        try:
            print("\n" + "="*70)
            print("DÉBUT DES TESTS - Switch Window Example")
            print("="*70 + "\n")
            
            self.driver.get(self.base_url)
            print(f"✓ Navigation vers: {self.base_url}")
            
            # Vérifier que la page est chargée
            assert "Practice Page" in self.driver.title
            self.log_result("SETUP-01", "Chargement de la page", "PASS", 
                          f"Titre: {self.driver.title}")
            return True
        except Exception as e:
            self.log_result("SETUP-01", "Chargement de la page", "FAIL", str(e))
            return False
    
    def test_01_verify_button_presence(self):
        """TC-01: Vérifier la présence du bouton 'Open Window'"""
        try:
            # Localiser le bouton avec ID
            open_window_btn = self.wait.until(
                EC.presence_of_element_located((By.ID, "openwindow"))
            )
            
            # Vérifier que le bouton est visible
            assert open_window_btn.is_displayed(), "Le bouton n'est pas visible"
            
            # Vérifier le texte du bouton
            button_text = open_window_btn.text
            assert "Open Window" in button_text, f"Texte incorrect: {button_text}"
            
            self.log_result("TC-01", "Vérification présence du bouton", "PASS",
                          f"Bouton trouvé avec le texte: '{button_text}'")
            return True
        except Exception as e:
            self.log_result("TC-01", "Vérification présence du bouton", "FAIL", str(e))
            self.take_screenshot("TC-01_FAIL")
            return False
    
    def test_02_verify_button_clickable(self):
        """TC-02: Vérifier que le bouton est cliquable"""
        try:
            open_window_btn = self.wait.until(
                EC.element_to_be_clickable((By.ID, "openwindow"))
            )
            
            # Vérifier que le bouton est activé
            assert open_window_btn.is_enabled(), "Le bouton n'est pas activé"
            
            self.log_result("TC-02", "Vérification bouton cliquable", "PASS",
                          "Le bouton est activé et cliquable")
            return True
        except Exception as e:
            self.log_result("TC-02", "Vérification bouton cliquable", "FAIL", str(e))
            self.take_screenshot("TC-02_FAIL")
            return False
    
    def test_03_open_new_window(self):
        """TC-03: Tester l'ouverture d'une nouvelle fenêtre"""
        try:
            # Sauvegarder le handle de la fenêtre principale
            main_window = self.driver.current_window_handle
            initial_windows = len(self.driver.window_handles)
            
            # Cliquer sur le bouton
            open_window_btn = self.wait.until(
                EC.element_to_be_clickable((By.ID, "openwindow"))
            )
            open_window_btn.click()
            print("    → Clic sur le bouton 'Open Window'")
            
            # Attendre l'ouverture de la nouvelle fenêtre
            self.wait.until(EC.number_of_windows_to_be(initial_windows + 1))
            
            # Vérifier qu'une nouvelle fenêtre est ouverte
            new_windows_count = len(self.driver.window_handles)
            assert new_windows_count == initial_windows + 1, \
                f"Nombre de fenêtres incorrect: {new_windows_count}"
            
            self.log_result("TC-03", "Ouverture nouvelle fenêtre", "PASS",
                          f"Fenêtres ouvertes: {initial_windows} → {new_windows_count}")
            return True
        except Exception as e:
            self.log_result("TC-03", "Ouverture nouvelle fenêtre", "FAIL", str(e))
            self.take_screenshot("TC-03_FAIL")
            return False
    
    def test_04_switch_to_new_window(self):
        """TC-04: Basculer vers la nouvelle fenêtre et vérifier son contenu"""
        try:
            # Obtenir tous les handles de fenêtres
            main_window = self.driver.window_handles[0]
            new_window = self.driver.window_handles[1]
            
            # Basculer vers la nouvelle fenêtre
            self.driver.switch_to.window(new_window)
            print(f"    → Basculement vers la nouvelle fenêtre: {new_window[:8]}...")
            
            # Attendre le chargement de la page
            time.sleep(2)
            
            # Vérifier l'URL de la nouvelle fenêtre
            new_url = self.driver.current_url
            assert "rahulshettyacademy.com" in new_url, \
                f"URL incorrecte: {new_url}"
            
            # Vérifier le titre de la page
            new_title = self.driver.title
            
            self.log_result("TC-04", "Basculement vers nouvelle fenêtre", "PASS",
                          f"URL: {new_url}, Titre: {new_title}")
            return True
        except Exception as e:
            self.log_result("TC-04", "Basculement vers nouvelle fenêtre", "FAIL", str(e))
            self.take_screenshot("TC-04_FAIL")
            return False
    
    def test_05_verify_new_window_content(self):
        """TC-05: Vérifier le contenu de la nouvelle fenêtre"""
        try:
            # Vérifier que nous sommes sur la nouvelle fenêtre
            assert len(self.driver.window_handles) == 2, "Nombre de fenêtres incorrect"
            
            # Chercher des éléments spécifiques dans la nouvelle fenêtre
            # (Le contenu exact dépend de ce qui s'ouvre)
            page_source = self.driver.page_source
            
            # Vérifier que la page contient du contenu
            assert len(page_source) > 0, "La page est vide"
            
            # Prendre une capture d'écran de la nouvelle fenêtre
            self.take_screenshot("TC-05_new_window_content")
            
            self.log_result("TC-05", "Vérification contenu nouvelle fenêtre", "PASS",
                          f"Contenu chargé: {len(page_source)} caractères")
            return True
        except Exception as e:
            self.log_result("TC-05", "Vérification contenu nouvelle fenêtre", "FAIL", str(e))
            self.take_screenshot("TC-05_FAIL")
            return False
    
    def test_06_switch_back_to_main_window(self):
        """TC-06: Retourner à la fenêtre principale"""
        try:
            # Basculer vers la fenêtre principale
            main_window = self.driver.window_handles[0]
            self.driver.switch_to.window(main_window)
            print(f"    → Retour à la fenêtre principale: {main_window[:8]}...")
            
            # Vérifier que nous sommes sur la bonne page
            assert self.base_url in self.driver.current_url, \
                "URL incorrecte après retour"
            
            # Vérifier que le bouton est toujours présent
            open_window_btn = self.driver.find_element(By.ID, "openwindow")
            assert open_window_btn.is_displayed(), "Bouton non trouvé"
            
            self.log_result("TC-06", "Retour à la fenêtre principale", "PASS",
                          f"URL: {self.driver.current_url}")
            return True
        except Exception as e:
            self.log_result("TC-06", "Retour à la fenêtre principale", "FAIL", str(e))
            self.take_screenshot("TC-06_FAIL")
            return False
    
    def test_07_close_new_window(self):
        """TC-07: Fermer la nouvelle fenêtre"""
        try:
            # Basculer vers la nouvelle fenêtre
            new_window = self.driver.window_handles[1]
            self.driver.switch_to.window(new_window)
            
            # Fermer la fenêtre
            self.driver.close()
            print("    → Fermeture de la nouvelle fenêtre")
            
            # Retourner à la fenêtre principale
            main_window = self.driver.window_handles[0]
            self.driver.switch_to.window(main_window)
            
            # Vérifier qu'il ne reste qu'une fenêtre
            windows_count = len(self.driver.window_handles)
            assert windows_count == 1, f"Nombre de fenêtres incorrect: {windows_count}"
            
            self.log_result("TC-07", "Fermeture nouvelle fenêtre", "PASS",
                          "Fenêtre fermée avec succès, retour à la principale")
            return True
        except Exception as e:
            self.log_result("TC-07", "Fermeture nouvelle fenêtre", "FAIL", str(e))
            self.take_screenshot("TC-07_FAIL")
            return False
    
    def test_08_multiple_window_opens(self):
        """TC-08: Tester l'ouverture de plusieurs fenêtres successives"""
        try:
            open_window_btn = self.driver.find_element(By.ID, "openwindow")
            
            # Ouvrir 2 nouvelles fenêtres
            for i in range(2):
                initial_count = len(self.driver.window_handles)
                open_window_btn.click()
                time.sleep(1)
                new_count = len(self.driver.window_handles)
                assert new_count == initial_count + 1, \
                    f"Échec ouverture fenêtre {i+1}"
                print(f"    → Fenêtre {i+1} ouverte")
            
            # Vérifier le nombre total de fenêtres (1 principale + 2 nouvelles)
            total_windows = len(self.driver.window_handles)
            assert total_windows == 3, f"Nombre de fenêtres incorrect: {total_windows}"
            
            self.log_result("TC-08", "Ouvertures multiples", "PASS",
                          f"Total de fenêtres ouvertes: {total_windows}")
            return True
        except Exception as e:
            self.log_result("TC-08", "Ouvertures multiples", "FAIL", str(e))
            self.take_screenshot("TC-08_FAIL")
            return False
    
    def take_screenshot(self, name):
        """Prendre une capture d'écran"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{name}_{timestamp}.png"
            self.driver.save_screenshot(filename)
            print(f"    📸 Capture d'écran: {filename}")
        except Exception as e:
            print(f"    ⚠ Erreur capture d'écran: {str(e)}")
    
    def print_summary(self):
        """Afficher le résumé des tests"""
        print("\n" + "="*70)
        print("RÉSUMÉ DES TESTS")
        print("="*70)
        
        total = len(self.results)
        passed = sum(1 for r in self.results if r["Status"] == "PASS")
        failed = total - passed
        success_rate = (passed / total * 100) if total > 0 else 0
        
        print(f"\nTotal de tests exécutés: {total}")
        print(f"✓ Tests réussis: {passed}")
        print(f"✗ Tests échoués: {failed}")
        print(f"Taux de réussite: {success_rate:.1f}%")
        
        print("\n" + "-"*70)
        print(f"{'ID':<12} {'Description':<40} {'Status':<8}")
        print("-"*70)
        for result in self.results:
            status_symbol = "✓" if result["Status"] == "PASS" else "✗"
            print(f"{result['ID']:<12} {result['Description']:<40} {status_symbol} {result['Status']}")
        print("="*70 + "\n")
    
    def teardown(self):
        """Nettoyage - Fermer toutes les fenêtres"""
        try:
            # Fermer toutes les fenêtres sauf la principale
            if len(self.driver.window_handles) > 1:
                main_window = self.driver.window_handles[0]
                for handle in self.driver.window_handles[1:]:
                    self.driver.switch_to.window(handle)
                    self.driver.close()
                self.driver.switch_to.window(main_window)
            
            print("\n✓ Nettoyage effectué")
        except Exception as e:
            print(f"\n⚠ Erreur lors du nettoyage: {str(e)}")
        finally:
            self.driver.quit()
            print("✓ Navigateur fermé\n")
    
    def run_all_tests(self):
        """Exécuter tous les tests"""
        try:
            if not self.setup():
                print("❌ Échec du setup, arrêt des tests")
                return
            
            # Liste des tests à exécuter
            tests = [
                self.test_01_verify_button_presence,
                self.test_02_verify_button_clickable,
                self.test_03_open_new_window,
                self.test_04_switch_to_new_window,
                self.test_05_verify_new_window_content,
                self.test_06_switch_back_to_main_window,
                self.test_07_close_new_window,
                self.test_08_multiple_window_opens
            ]
            
            # Exécuter chaque test
            for test in tests:
                try:
                    test()
                    time.sleep(1)  # Pause entre les tests
                except Exception as e:
                    print(f"❌ Erreur inattendue: {str(e)}")
            
            # Afficher le résumé
            self.print_summary()
            
        except Exception as e:
            print(f"\n❌ Erreur critique: {str(e)}")
        finally:
            self.teardown()

# Point d'entrée du script
if __name__ == "__main__":
    print("\n" + "🚀 "*35)
    print("TEST AUTOMATISÉ - SWITCH WINDOW EXAMPLE")
    print("Site: Rahul Shetty Academy - AutomationPractice")
    print("🚀 "*35 + "\n")
    
    # Créer et exécuter les tests
    test_suite = TestSwitchWindow()
    test_suite.run_all_tests()
    
    print("\n✅ Exécution terminée !")
