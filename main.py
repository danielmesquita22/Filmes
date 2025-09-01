
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, SlideTransition
from kivy.properties import StringProperty, ListProperty
import random

class BoasVindasScreen(Screen):
    pass

class SugestaoScreen(Screen):
    filme_sugerido = StringProperty("")
    def sugerir_filme(self, genero):
        if genero == 'Ação':
            filme = random.choice(['Matrix', 'Vingadores', 'John Wick', 'Mad Max', 'Gladiador'])
        elif genero == 'Comédia':
            filme = random.choice(['Se Beber, Não Case', 'As Branquelas', 'O Máskara', 'Superbad', 'Click'])
        elif genero == 'Animação':
            filme = random.choice(['Toy Story', 'O Rei Leão', 'Divertida Mente', 'Shrek', 'Procurando Nemo'])
        else:
            filme = ''
        if filme:
            self.filme_sugerido = 'Sugestão: ' + filme
        else:
            self.filme_sugerido = 'Escolha um gênero.'

class FavoritosScreen(Screen):
    pass

class MeuApp(App):
    nome_usuario = StringProperty("")
    favoritos = ListProperty([])

    def build(self):
        sm = ScreenManager(transition=SlideTransition(duration=0.4))
        sm.add_widget(BoasVindasScreen(name='boasvindas'))
        sm.add_widget(SugestaoScreen(name='sugestao'))
        sm.add_widget(FavoritosScreen(name='favoritos'))
        return sm

    def set_nome(self, nome):
        self.nome_usuario = nome

    def add_favorito(self, filme):
        if filme and filme not in self.favoritos and 'Sugestão:' in filme:
            self.favoritos.append(filme.replace('Sugestão: ',''))

    def limpar_favoritos(self):
        self.favoritos = []

if __name__ == '__main__':
    MeuApp().run()
