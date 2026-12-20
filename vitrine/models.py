from django.db import models


class Coordonnees(models.Model):
    """Identité commune aux demandes reçues par le site public."""

    prenom = models.CharField("Prénom", max_length=100)
    nom = models.CharField("Nom", max_length=100)
    email = models.EmailField("E-mail")
    telephone = models.CharField("Téléphone", max_length=30)
    recu_le = models.DateTimeField("Reçu le", auto_now_add=True)

    class Meta:
        abstract = True
        ordering = ["-recu_le"]

    @property
    def nom_complet(self):
        return f"{self.prenom} {self.nom}"


class MessageContact(Coordonnees):
    message = models.TextField("Message", max_length=2000)
    traite = models.BooleanField("Traité", default=False)

    class Meta(Coordonnees.Meta):
        verbose_name = "message de contact"
        verbose_name_plural = "messages de contact"

    def __str__(self):
        return f"Message de {self.nom_complet} ({self.recu_le:%d/%m/%Y})"
