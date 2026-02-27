'''JutPy es una libreria de Python de alto nivel diseñada para crear interfases 
graficas de usuario (UI) web sin necesidad de escribir codigo HTML o JavaScript'''

import justpy as jp

def app():
    wp = jp.QuasarPage()
    h1 = jp.QDiv(a=wp, text="Analysis of Course Reviews", classes="text-h3 text-center q-pa-md")
    p1 = jp.QDiv(a=wp, text="These graphs represent course reviews analysis")
    
    return wp

jp.justpy(app)