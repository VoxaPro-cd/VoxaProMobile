import flet as ft
from logique import analyser_commande_media, contact_correspond_recherche, repondre_ia
FOND, CARTE, VERT, BULLE_MOI, TEXTE, GRIS = "#111b21", "#202c33", "#00a884", "#005c4b", "#e9edef", "#8696a0"
def main(page: ft.Page):
 page.title, page.bgcolor, page.theme_mode = "VoxaPro", FOND, ft.ThemeMode.DARK
 page.window.width, page.window.height, page.padding = 412, 915, 12
 contacts = [{"nom": "VoxaPro IA", "numero": "Gemini", "dernier_message": "Tape un message, /photo ou /video"}, {"nom": "Mechack Singoma", "numero": "+243818679716", "dernier_message": "Bienvenue sur VoxaPro mobile"}]
 messages = {"VoxaPro IA": [{"auteur": "ia", "texte": "Salut ! Essaie /photo ou /video + ta description."}], "Mechack Singoma": [{"auteur": "ia", "texte": "Discussion prete sur telephone et ordinateur."}]}
 actif = {"nom": "VoxaPro IA"}
 champ_user = ft.TextField(label="Nom", value="Mechack")
 champ_mdp = ft.TextField(label="Mot de passe", password=True, can_reveal_password=True)
 champ_recherche = ft.TextField(hint_text="Rechercher un contact ou numero...")
 liste_contacts = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)
 liste_messages = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)
 champ_message = ft.TextField(hint_text="Message, /photo ou /video...", expand=True)
 titre_chat = ft.Text("VoxaPro IA", size=18, weight=ft.FontWeight.BOLD, color=TEXTE)
 def afficher_contacts(e=None):
  liste_contacts.controls.clear()
  for c in contacts:
   if not contact_correspond_recherche(c, champ_recherche.value or ""):
    continue
   nom = c["nom"]
   carte = ft.Container(bgcolor=CARTE, border_radius=12, padding=12, on_click=lambda _, n=nom: ouvrir_discussion(n), content=ft.Column(spacing=2, controls=[ft.Text(nom, weight=ft.FontWeight.BOLD, color=TEXTE), ft.Text(c["numero"], size=12, color=VERT), ft.Text(c["dernier_message"], size=12, color=GRIS)]))
   liste_contacts.controls.append(carte)
  page.update()
 def afficher_messages():
  liste_messages.controls.clear()
  nom = actif["nom"]
  for i, m in enumerate(messages.get(nom, [])):
   est_moi = m["auteur"] == "moi"
   def supprimer(_, idx=i, n=nom):
    messages[n].pop(idx)
    afficher_messages()
   bulle = ft.Container(bgcolor=BULLE_MOI if est_moi else CARTE, border_radius=12, padding=10, content=ft.Column(spacing=4, controls=[ft.Text(m["texte"], color=TEXTE), ft.TextButton("Supprimer", on_click=supprimer)]))
   align = ft.MainAxisAlignment.END if est_moi else ft.MainAxisAlignment.START
   liste_messages.controls.append(ft.Row(alignment=align, controls=[bulle]))
  page.update()
 def envoyer_message(e=None):
  brut = (champ_message.value or "").strip()
  if not brut:
   return
  nom = actif["nom"]
  messages.setdefault(nom, []).append({"auteur": "moi", "texte": brut})
  champ_message.value = ""
  mode, contenu = analyser_commande_media(brut)
  if nom == "VoxaPro IA":
   rep = f"[VIDEO] Pret pour Gemini : {contenu}" if mode == "video" else (f"[PHOTO] Pret pour Gemini : {contenu}" if mode == "photo" else repondre_ia(contenu))
   messages[nom].append({"auteur": "ia", "texte": rep})
  afficher_messages()
 champ_recherche.on_change = afficher_contacts
 ecran_connexion = ft.Column(alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER, expand=True, controls=[ft.Text("BIENVENUE SUR VOXAPRO", size=22, weight=ft.FontWeight.BOLD, color=VERT), champ_user, champ_mdp, ft.Button("Se connecter", bgcolor=VERT, color=FOND, on_click=lambda _: montrer_onglet("contacts"))])
 ecran_contacts = ft.Column(expand=True, controls=[ft.Text("Repertoire & Contacts", size=19, weight=ft.FontWeight.BOLD, color=TEXTE), champ_recherche, liste_contacts])
 ecran_chat = ft.Column(expand=True, controls=[titre_chat, liste_messages, ft.Row(controls=[champ_message, ft.Button("Envoyer", bgcolor=VERT, color=FOND, on_click=envoyer_message)])])
 zone = ft.Container(expand=True, content=ecran_connexion)
 def montrer_onglet(nom_onglet: str):
  if nom_onglet == "contacts":
   afficher_contacts()
   zone.content = ecran_contacts
  else:
   titre_chat.value = actif["nom"]
   afficher_messages()
   zone.content = ecran_chat
  page.update()
 def ouvrir_discussion(nom_contact: str):
  actif["nom"] = nom_contact
  montrer_onglet("chat")
 barre = ft.Row(alignment=ft.MainAxisAlignment.SPACE_EVENLY, controls=[ft.TextButton("Contacts", on_click=lambda _: montrer_onglet("contacts")), ft.TextButton("Discussion", on_click=lambda _: montrer_onglet("chat"))])
 page.add(zone, barre)
ft.run(main)
