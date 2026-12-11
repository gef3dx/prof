from django import forms

INPUT_CLASS = (
    "w-full rounded-lg border border-gray-300 bg-white px-3 py-2 text-sm text-gray-800 "
    "focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
)
CHECKBOX_CLASS = (
    "rounded border-gray-300 text-indigo-600 shadow-sm "
    "focus:ring-indigo-500 h-4 w-4"  # стандартный компактный чекбокс
)
FILE_CLASS = ""  # при желании можно стилизовать
LABEL_CLASS = "mt-4 font-bold"


class StyledFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            widget = field.widget

            # (опционально) передаём класс для label
            if hasattr(widget, "attrs"):
                widget.attrs["label_class"] = LABEL_CLASS

            existing = widget.attrs.get("class", "")

            # 👇 новые условия
            if isinstance(widget, forms.FileInput):
                widget.attrs["class"] = f"{existing} {FILE_CLASS}".strip()

            elif isinstance(widget, forms.Textarea):
                widget.attrs["class"] = f"{existing} {INPUT_CLASS}".strip()
                widget.attrs.setdefault("rows", 4)
                widget.attrs.pop("cols", None)

            # 👇 обрабатываем чекбоксы отдельно
            elif isinstance(widget, forms.CheckboxInput):
                widget.attrs["class"] = f"{existing} {CHECKBOX_CLASS}".strip()

            # 👇 если нужно и для радиокнопок – можно добавить
            # elif isinstance(widget, forms.RadioSelect):
            #     widget.attrs["class"] = f"{existing} ...".strip()

            else:
                # все остальные поля (текст, email, number, password, select и т.д.)
                widget.attrs["class"] = f"{existing} {INPUT_CLASS}".strip()

            # добавляем id для привязки label (не обязательно, но полезно)
            widget.attrs.setdefault("id", f"id_{name}")
