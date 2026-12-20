// Lecture du QR code d'un site. N'ouvre que des adresses du même domaine que l'application.
export function scanQr() {
  return {
    erreur: "",
    async demarrer() {
      const { Html5Qrcode } = await import("html5-qrcode");
      const lecteur = new Html5Qrcode("lecteur");
      try {
        await lecteur.start({ facingMode: "environment" }, { fps: 10, qrbox: 250 }, async (texte) => {
          let url;
          try {
            url = new URL(texte, window.location.origin);
          } catch {
            this.erreur = "QR code illisible.";
            return;
          }
          if (url.origin !== window.location.origin) {
            this.erreur = "Ce QR code ne correspond pas à un site NETSUP.";
            return;
          }
          await lecteur.stop();
          window.location.assign(url.pathname + url.search);
        });
      } catch {
        this.erreur = "Caméra indisponible : autorisez son accès ou choisissez le site dans la liste.";
      }
    },
  };
}
