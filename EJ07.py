def copiar_texto(origen: str, destino: str, encoding="utf-8") -> None:
    with open(origen, "r", encoding=encoding) as f_in:
        contenido = f_in.read()
    with open(destino, "w", encoding=encoding) as f_out:
        f_out.write(contenido)


def copiar_binario(origen: str, destino: str) -> None:
    with open(origen, "rb") as f_in, open(destino, "wb") as f_out:
        while True:
            bloque = f_in.read(4096)
            if not bloque:
                break
            f_out.write(bloque)


if __name__ == "__main__":
    pass
