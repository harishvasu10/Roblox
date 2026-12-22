from patch_util import edit
edit("../src/film.luau", [
    ("mix(-5, 7.2, k)", "mix(-5, 6.2, k)"), ("mix(-3, 6.6, k), 3.75", "mix(-3, 5.7, k), 3.75"),
    ("Brightness = 1.3 + .5 * sin(t * 23)", "Brightness = .8 + .3 * sin(t * 23)"),
])
