import requests
from django.core.management.base import BaseCommand
from countries.models import Country

class Command(BaseCommand):
    help = "importer les pays depuis l'API REST Countries"
    
    API_URL = "https://restcountries.com/v3.1/all?fields=name,cca2,cca3,capital,region,subregion,population,area,flags,currencies"
    
    def handle(self, *args, **options):
        self.stdout.write("importation des pays ")
        
        try:
            response = requests.get(self.API_URL, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            self.stdout.write(f"{len(data)} pays trouvés")
            
            created = 0
            updated = 0
            
            for country_data in data:
                cca3 = country_data.get("cca3")
                if not cca3:
                    continue
                
                country_info = {
                    "cca2": country_data.get("cca2", ""),
                    "name": country_data.get("name", {}).get("common", ""),
                    "capital": ", ".join(country_data.get("capital", [])) if country_data.get("capital") else "",
                    "region": country_data.get("region", ""),
                    "subregion": country_data.get("subregion", ""),
                    "population": country_data.get("population", 0),
                    "area": country_data.get("area"),
                    "flag": country_data.get("flags", {}).get("png", ""),
                    "currencies": country_data.get("currencies"),
                }
                
                obj, is_created = Country.objects.update_or_create(
                    cca3=cca3,
                    defaults=country_info
                )
                
                if is_created:
                    created += 1
                else:
                    updated += 1
            
            self.stdout.write(
                self.style.SUCCESS(
                    f"terminé avec succès créés : {created}, mis à jour : {updated}"
                )
            )
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Erreur : {e}"))
