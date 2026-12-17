"""Generate the static terms-of-service pages served by GitHub Pages from docs/."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs"

PAGE = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{css}">
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def section(title: str, *paragraphs: str) -> str:
    return f"<h2>{esc(title)}</h2>\n" + "\n".join(f"<p>{p}</p>" for p in paragraphs)


def terms_body(app: dict, pub: dict, date: str) -> str:
    name = esc(app["name"])
    email = esc(pub["email"])
    mail = f'<a href="mailto:{email}">{email}</a>'
    parts = [
        f"<h1>Términos del servicio de {name}</h1>",
        f'<p class="meta">Última actualización: {esc(date)}</p>',
        section(
            "1. Quién presta el servicio",
            f"{name} (paquete <code>{esc(app['package'])}</code>) es {esc(app['summary'])}. "
            f"La publica en Google Play {esc(pub['developer_name'])}, nombre comercial de "
            f"{esc(pub['legal_name'])}, con domicilio en {esc(pub['location'])}.",
            f"Para cualquier consulta, reclamación o aviso legal puedes escribir a {mail}.",
        ),
        section(
            "2. Aceptación",
            f"Al descargar o usar {name} aceptas estos términos. Si no estás de acuerdo, no uses la "
            "aplicación. Estos términos se aplican junto con las condiciones de Google Play.",
        ),
        section(
            "3. Quién puede usarla",
            "Debes tener al menos 14 años. Si eres menor de edad, necesitas el permiso de tu madre, "
            "padre o tutor legal.",
        ),
    ]
    n = 4
    if app["account"]:
        parts.append(section(
            f"{n}. Tu cuenta",
            "Algunas funciones requieren crear una cuenta. Eres responsable de que los datos que "
            "facilitas sean correctos y de mantener tu contraseña en secreto. Puedes pedir que "
            f"eliminemos tu cuenta y tus datos en cualquier momento escribiendo a {mail}.",
        ))
        n += 1
    if app["ai"]:
        parts.append(section(
            f"{n}. Funciones de inteligencia artificial",
            "Algunos resultados se generan de forma automática con servicios de inteligencia "
            "artificial de terceros. Pueden ser incompletos, inexactos o inadecuados para tu caso. "
            "Revísalos antes de usarlos y no los tomes como asesoramiento profesional.",
            "Para generarlos enviamos a esos servicios el texto o la imagen que introduces. No "
            "introduzcas datos personales sensibles.",
        ))
        n += 1
    if app.get("extra"):
        parts.append(section(f"{n}. Resultados que muestra la aplicación", esc(app["extra"])))
        n += 1
    if app["user_content"]:
        parts.append(section(
            f"{n}. Contenido que publicas",
            "Las imágenes y textos que publicas en la aplicación pueden verlos otros usuarios. "
            "Sigues siendo responsable de ellos y nos concedes una licencia gratuita y no exclusiva "
            "para alojarlos y mostrarlos dentro de la aplicación mientras estén publicados.",
            "No está permitido publicar contenido ilegal, sexual explícito, violento, que acose o "
            "discrimine a otras personas, o que infrinja derechos de terceros. Puedes denunciar "
            "contenido desde la propia aplicación o por correo; retiraremos el que incumpla estas "
            "normas y podremos suspender las cuentas que lo publiquen.",
        ))
        n += 1
    if app["sharing"]:
        parts.append(section(
            f"{n}. Listas compartidas",
            "Si compartes una lista, las personas con las que la compartes podrán verla y "
            "modificarla. Comparte solo con quien confíes.",
        ))
        n += 1
    if app["subscriptions"]:
        parts.append(section(
            f"{n}. Suscripciones y pagos",
            "Las funciones de pago se contratan mediante la facturación de Google Play. El precio, "
            "la duración y la renovación se muestran antes de confirmar la compra.",
            "Las suscripciones se renuevan automáticamente al final de cada periodo salvo que las "
            "canceles en Google Play (Pagos y suscripciones) antes de la renovación. Al cancelar "
            "conservas el acceso hasta el final del periodo ya pagado.",
            "Al solicitar que el contenido digital se te facilite de inmediato aceptas que, una vez "
            "comenzado el suministro, pierdes el derecho de desistimiento, de acuerdo con la "
            "normativa de consumo. Los reembolsos se gestionan según las políticas de Google Play, "
            f"sin perjuicio de los derechos que te reconoce la ley. También puedes escribirnos a {mail}.",
        ))
        n += 1
    if app["ads"]:
        parts.append(section(
            f"{n}. Publicidad",
            "La aplicación es gratuita y muestra anuncios de Google AdMob. Los anunciantes son "
            "responsables de sus anuncios y de los productos que ofrecen.",
        ))
        n += 1
    parts += [
        section(
            f"{n}. Uso aceptable",
            "No uses la aplicación para fines ilegales, no intentes acceder a partes no autorizadas "
            "del servicio, no la copies ni la descompiles salvo en lo que la ley permita, y no "
            "interfieras en su funcionamiento.",
        ),
        section(
            f"{n + 1}. Propiedad intelectual",
            f"La aplicación, su diseño y su código pertenecen a {esc(pub['legal_name'])} o a sus "
            "licenciantes. Te concedemos una licencia personal, gratuita, no exclusiva e "
            "intransferible para usarla en tus dispositivos.",
        ),
        section(
            f"{n + 2}. Disponibilidad y cambios en la aplicación",
            "Ofrecemos la aplicación tal cual está. Podemos modificarla, dejar de actualizarla o "
            "retirarla. Si retiramos una función de pago, te avisaremos con antelación razonable y "
            "no se renovarán las suscripciones afectadas.",
        ),
        section(
            f"{n + 3}. Responsabilidad",
            "En la medida en que la ley lo permita, no respondemos de daños indirectos ni de "
            "pérdidas de datos causadas por un uso indebido de la aplicación. Nada en estos "
            "términos limita los derechos que te reconoce la normativa de protección de los "
            "consumidores.",
        ),
        section(
            f"{n + 4}. Privacidad",
            f'Tratamos tus datos según la <a href="{esc(app["privacy_url"])}">política de privacidad '
            f"de {name}</a>."
            if app["privacy_url"]
            else "Tratamos tus datos según la política de privacidad enlazada en la ficha de la "
            "aplicación en Google Play.",
        ),
        section(
            f"{n + 5}. Cambios en estos términos",
            "Si cambiamos estos términos publicaremos la nueva versión en esta página con su fecha. "
            "Si el cambio es importante, te avisaremos en la aplicación.",
        ),
        section(
            f"{n + 6}. Ley aplicable",
            f"Estos términos se rigen por la ley de {esc(pub['governing_law'])}. Si eres "
            "consumidor, puedes presentar una reclamación ante los tribunales de tu domicilio.",
        ),
    ]
    return "\n".join(parts)


def privacy_body(app: dict, pub: dict, date: str) -> str:
    """Policy for apps with no account or backend; the only third party is AdMob when ads are on."""
    name = esc(app["name"])
    email = esc(pub["email"])
    google = '<a href="https://policies.google.com/privacy">política de privacidad de Google</a>'
    if app["ads"]:
        data = section(
            "Qué datos tratamos",
            f"{name} no pide cuenta y los datos que introduces se procesan solo en tu dispositivo: "
            "no se envían a nuestros servidores y se borran al desinstalar la aplicación.",
            "La aplicación muestra anuncios de Google AdMob y solo usa internet para ellos. AdMob "
            "puede recoger el identificador de publicidad del dispositivo, la dirección IP "
            "aproximada, información del dispositivo y datos de uso para mostrar y medir anuncios, "
            f"según la {google}.",
            "Al abrir la aplicación por primera vez te pedimos tu consentimiento para los anuncios "
            "personalizados. Puedes cambiar esa elección desde los ajustes de la aplicación, y "
            "restablecer o desactivar el identificador de publicidad en los ajustes de Android.",
        )
        rights = section(
            "Tus derechos",
            "Nosotros no guardamos datos personales tuyos. Para los datos que trata Google con fines "
            f"publicitarios, consulta la {google}. Si tienes cualquier duda puedes escribir a {email}.",
        )
    else:
        data = section(
            "Qué datos tratamos",
            f"{name} no recopila, almacena en servidores ni comparte datos personales. No pide "
            "cuenta, no usa permisos del dispositivo, no se conecta a internet y no incluye "
            "publicidad ni herramientas de analítica.",
            "Los datos que introduces se procesan solo en tu dispositivo para mostrarte el "
            "resultado, y se borran al desinstalar la aplicación.",
        )
        rights = section(
            "Tus derechos",
            "Como no tratamos datos personales, no hay datos que consultar, rectificar o suprimir. "
            f"Si tienes cualquier duda puedes escribir a {email}.",
        )
    return "\n".join([
        f"<h1>Política de privacidad de {name}</h1>",
        f'<p class="meta">Última actualización: {esc(date)}</p>',
        section(
            "Responsable",
            f"{esc(pub['legal_name'])} ({esc(pub['developer_name'])}), {esc(pub['location'])}. "
            f'Contacto: <a href="mailto:{email}">{email}</a>.',
        ),
        data,
        rights,
        section(
            "Cambios",
            "Si cambia lo que trata la aplicación, actualizaremos esta política antes de hacerlo "
            "y lo indicaremos en la ficha de Google Play.",
        ),
    ])


def index_body(apps: list, pub: dict) -> str:
    items = "\n".join(
        f'<li><a href="terms/{esc(a["slug"])}/">{esc(a["name"])}</a></li>' for a in apps
    )
    return (
        f"<h1>{esc(pub['developer_name'])}: términos del servicio</h1>\n"
        f"<ul>\n{items}\n</ul>\n"
        f'<p>Contacto: <a href="mailto:{esc(pub["email"])}">{esc(pub["email"])}</a></p>'
    )


def main() -> None:
    data = json.loads((ROOT / "apps.json").read_text(encoding="utf-8"))
    pub, date = data["publisher"], data["effective_date"]
    OUT.mkdir(exist_ok=True)
    (OUT / ".nojekyll").write_text("")
    (OUT / "index.html").write_text(
        PAGE.format(title=f"{pub['developer_name']}: términos", css="style.css",
                    body=index_body(data["apps"], pub)),
        encoding="utf-8",
    )
    for app in data["apps"]:
        target = OUT / "terms" / app["slug"]
        target.mkdir(parents=True, exist_ok=True)
        (target / "index.html").write_text(
            PAGE.format(title=f"Términos del servicio de {app['name']}", css="../../style.css",
                        body=terms_body(app, pub, app.get("updated", date))),
            encoding="utf-8",
        )
        if app.get("privacy_page"):
            target = OUT / "privacy" / app["slug"]
            target.mkdir(parents=True, exist_ok=True)
            (target / "index.html").write_text(
                PAGE.format(title=f"Política de privacidad de {app['name']}", css="../../style.css",
                            body=privacy_body(app, pub, app.get("updated", date))),
                encoding="utf-8",
            )


if __name__ == "__main__":
    main()
