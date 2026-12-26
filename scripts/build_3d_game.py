import os
import sys
import urllib.request
from direct.showbase.ShowBase import ShowBase
from panda3d.core import AmbientLight, DirectionalLight, Vec4

ASSETS_DIR = "assets"

# Lista de modelos 3D gratuitos (.glb) para baixar automaticamente
MODELOS_3D = [
    {
        "arquivo": "capacete.glb",
        "url": "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/DamagedHelmet/glTF-Binary/DamagedHelmet.glb",
        "pos": (0, 10, 0),
        "escala": 1.6,
    },
    {
        "arquivo": "pato.glb",
        "url": "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/Duck/glTF-Binary/Duck.glb",
        "pos": (-3.5, 11, -1.2),
        "escala": 0.015,
    },
    {
        "arquivo": "abacate.glb",
        "url": "https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/Avocado/glTF-Binary/Avocado.glb",
        "pos": (3.5, 11, -1.0),
        "escala": 22.0,
    },
]


def baixar_todos_modelos():
    os.makedirs(ASSETS_DIR, exist_ok=True)
    for item in MODELOS_3D:
        caminho = os.path.join(ASSETS_DIR, item["arquivo"])
        if not os.path.exists(caminho):
            print(f"Baixando {item['arquivo']}...")
            urllib.request.urlretrieve(item["url"], caminho)


class Jogo3DDebian(ShowBase):
    def __init__(self):
        super().__init__()
        self.setBackgroundColor(0.06, 0.08, 0.14, 1)

        # Iluminação da cena
        luz_ambiente = AmbientLight("luz_ambiente")
        luz_ambiente.setColor(Vec4(0.6, 0.6, 0.7, 1))
        self.render.setLight(self.render.attachNewNode(luz_ambiente))

        luz_direcional = DirectionalLight("luz_direcional")
        luz_direcional.setColor(Vec4(0.95, 0.92, 0.85, 1))
        np_dir = self.render.attachNewNode(luz_direcional)
        np_dir.setHpr(35, -40, 0)
        self.render.setLight(np_dir)

        # Carrega todos os modelos 3D baixados em um único grupo
        self.cena = self.render.attachNewNode("cena_3d")
        self.objetos = []

        for item in MODELOS_3D:
            caminho = os.path.join(ASSETS_DIR, item["arquivo"])
            if os.path.exists(caminho):
                modelo = self.loader.loadModel(caminho)
                modelo.reparentTo(self.cena)
                modelo.setPos(*item["pos"])
                modelo.setScale(item["escala"])
                self.objetos.append(modelo)

        # Controles simples (W/A/S/D ou setas)
        self.teclas = {}
        for tecla in ["w", "a", "s", "d", "arrow_left", "arrow_right", "arrow_up", "arrow_down", "escape"]:
            self.accept(tecla, self.set_tecla, [tecla, True])
            self.accept(f"{tecla}-up", self.set_tecla, [tecla, False])

        self.taskMgr.add(self.atualizar, "atualizar_jogo_3d")

    def set_tecla(self, tecla, pressionada):
        if tecla == "escape" and pressionada:
            sys.exit(0)
        self.teclas[tecla] = pressionada

    def atualizar(self, task):
        dt = globalClock.getDt()

        # Gira os modelos devagar para dar vida à cena
        for obj in self.objetos:
            obj.setH(obj.getH() + 25 * dt)

        # Move a câmera/cena com WASD ou setas
        if self.teclas.get("arrow_left") or self.teclas.get("a"):
            self.cena.setX(self.cena.getX() + 5 * dt)
        if self.teclas.get("arrow_right") or self.teclas.get("d"):
            self.cena.setX(self.cena.getX() - 5 * dt)
        if self.teclas.get("arrow_up") or self.teclas.get("w"):
            self.cena.setY(self.cena.getY() - 5 * dt)
        if self.teclas.get("arrow_down") or self.teclas.get("s"):
            self.cena.setY(self.cena.getY() + 5 * dt)

        return task.cont


if __name__ == "__main__":
    baixar_todos_modelos()
    if "--download-only" in sys.argv:
        print("Todos os modelos 3D foram baixados com sucesso.")
        sys.exit(0)
    app = Jogo3DDebian()
    app.run()
