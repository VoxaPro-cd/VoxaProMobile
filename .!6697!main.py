import flet as ft
from logique import (
    analyser_commande_media,
    contact_correspond_recherche,
    repondre_ia,
)

FOND = "#111b21"
CARTE = "#202c33"
VERT = "#00a884"
BULLE_MOI = "#005c4b"
TEXTE = "#e9edef"
GRIS = "#8696a0"


def main(page: ft.Page):
    page.title = "VoxaPro"
    page.bgcolor = FOND
    page.theme_mode = ft.ThemeMode.DARK
    page.window.width = 412
    page.window.height = 915
    page.padding = 12

    contacts = [
        {
            "nom": "VoxaPro IA",
            "numero": "Gemini",
            "dernier_message": "Tape un message, /photo ou /video",
        },
        {
            "nom": "Mechack Singoma",
            "numero": "+243818679716",
            "dernier_message": "Bienvenue sur VoxaPro mobile",
        },
    ]
    messages: dict[str, list[dict]] = {
        "VoxaPro IA": [
            {"auteur": "ia", "texte": "Salut ! Essaie /photo ou /video + ta description."}
        ],
        "Mechack Singoma": [
            {"auteur": "ia", "texte": "Discussion prête sur téléphone et ordinateur."}
        ],
    }
    actif = {"nom": "VoxaPro IA"}

    champ_user = ft.TextField(label="Nom d'utilisateur", value="Mechack")
    champ_mdp = ft.TextField(label="Mot de passe", password=True, can_reveal_password=True)
    champ_recherche = ft.TextField(hint_text="Rechercher un contact ou numéro...")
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
            liste_contacts.controls.append(
                ft.Container(
                    bgcolor=CARTE,
                    border_radius=12,
                    padding=12,
                    on_click=lambda _, n=nom: ouvrir_discussion(n),
                    content=ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(nom, weight=ft.FontWeight.BOLD, color=TEXTE),
                            ft.Text(c["numero"], size=12, color=VERT),
                            ft.Text(c["dernier_message"], size=12, color=GRIS),
                        ],
                    ),
                )
            )
        page.update()

    def afficher_messages():
        liste_messages.controls.clear()
        nom = actif["nom"]
        for i, m in enumerate(messages.get(nom, [])):
            est_moi = m["auteur"] == "moi"

            def supprimer(_, idx=i, n=nom):
                messages[n].pop(idx)
                afficher_messages()

            liste_messages.controls.append(
