# import flet as ft

# def main_page(page: ft.Page):
#     page.title = 'Мое первое приложение'
#     page.theme_mode = ft.ThemeMode.LIGHT

#     text_hello = ft.Text(value='Hello world')
#     text_hello.value= 'Hello Ulan'
#     # text_hello = 'Hello world'

#     name_input = ft.TextField()

#     elavated_button = ft.ElevatedButton('send', icon=ft.Icons.SEND, color=ft.Colors.RED, icon_color=ft.Colors.GREEN)
#     text_button = ft.TextButton('send')
#     icon_button = ft.IconButton(icon=ft.Icons.SEND)

    
#     page.add(text_hello, name_input, elavated_button, text_button, icon_button)

# ft.app(main_page)
# ft.app(main_page, view=ft.AppView.WEB_BROWSER)


import flet as ft

def main(page: ft.Page):
    count = 0

    text_hello = ft.Text("Нажато: 0 раз")

    def button_click(e):
        nonlocal count
        count += 1
        text_hello.value = f"Нажато: {count} раз"
        page.update()

    def reset_click(e):
        nonlocal count
        count = 0
        text_hello.value = "Нажато: 0 раз"
        page.update()

    btn = ft.ElevatedButton("Нажми меня", on_click=button_click)
    reset_btn = ft.ElevatedButton("Сброс", on_click=reset_click)

    page.add(text_hello, btn, reset_btn)

ft.app(target=main)
# ft.app(main_page, view=ft.AppView.WEB_BROWSER)

