# Aprendendo o básico

from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.image import AsyncImage
from kivy.uix.floatlayout import FloatLayout


class MainApp(App):
    def build(self):
        # Usa layout para ter mais widgets
        layout = FloatLayout()

        # Cria os widget e define suas proporções
        img = AsyncImage(
            source='https://ivotheca.neocities.org/assets/galeria/outros/boneco%20cossaco%20(2026).jpg',
            size_hint=(1, .5),
            pos_hint={'center_x': .5, 'center_y': .6}
        )

        label = Label(
            text='Olá mundo',
            size_hint=(1, .1),
            pos_hint={'center_x': .5, 'center_y': .2}
        )

        # Os adiciona no layout e retorna
        layout.add_widget(img)
        layout.add_widget(label)
        return layout

# Só é executado quando o ficheiro é o ponto de entrada do programa
# (semelhante ao main() em java):
if __name__ == '__main__':
    MainApp().run()