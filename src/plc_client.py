# -*- coding: utf-8 -*-
import time
import snap7
from snap7.util import set_bool, set_int, get_bool

class PLCClient:
    def __init__(self, ip, rack, slot):
        self.client = snap7.client.Client()
        self.client.connect(ip, rack, slot)
        if not self.client.get_connected():
            raise RuntimeError("No se pudo conectar al PLC.")

    def close(self):
        try:
            self.client.disconnect()
        except:
            pass

    def read_ack(self, db_number):
        # Lee 1 byte (offset 2) y devuelve bit1 (Ack)
        data = self.client.db_read(db_number, 2, 1)
        return get_bool(data, 0, 1)

    def write_event(self, db_number, color_code, object_ready):
        # Construye un buffer de 3 bytes: 0..1 INT, 2 Flags
        data = bytearray(3)
        set_int(data, 0, int(color_code))
        set_bool(data, 2, 0, bool(object_ready))  # bit0 = ObjectReady
        # NOTA: Ack lo escribe el PLC, no el PC
        self.client.db_write(db_number, 0, data)

    def handshake_event(self, db_number, color_code, ack_timeout=1.0):
        # Paso 1: subir ObjectReady con ColorCode
        self.write_event(db_number, color_code, True)
        # Paso 2: esperar Ack del PLC
        t0 = time.time()
        ack = False
        while time.time() - t0 < ack_timeout:
            if self.read_ack(db_number):
                ack = True
                break
            time.sleep(0.01)
        # Paso 3: bajar ObjectReady
        self.write_event(db_number, color_code, False)
        return ack
