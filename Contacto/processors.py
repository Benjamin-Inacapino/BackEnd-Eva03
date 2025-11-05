from .models import LinkRed as LinkRedes

def contexto_redes(requst):
    ctx = {}
    links = LinkRedes.objects.all()

    ctx["RedesSociales"] = links

    return ctx
