def generar_zpl_ubicacion(stoloc):
    return f"""
^XA

^PW710
^LL203
^LH0,0

^FO180,45^BY3,2,80
^BCN,80,N,N,N
^FD{stoloc}^FS

^FO0,130^A0N,36,36^FB710,1,0,C,0^FD{stoloc}^FS

^XZ
"""