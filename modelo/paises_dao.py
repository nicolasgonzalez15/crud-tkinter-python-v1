from modelo.consultas_dao import listar_paises

class PaisManager:
    def __init__(self):
        self.paises = []
        self.cargar_paises()
    
    def cargar_paises(self):
        x = listar_paises()
        self.paises = [{'id': 0, 'Nombre': 'Seleccione Uno'}]
        for pais in x:
            self.paises.append({'id': pais[0], 'Nombre': pais[1]})
    
    def get_nombres(self):
        return [pais['Nombre'] for pais in self.paises]
    
    def get_id_por_indice(self, index):
        if 0 <= index < len(self.paises):
            return self.paises[index]['id']
        return None
    
    def get_id_por_nombre(self, nombre):
        for pais in self.paises:
            if pais['Nombre'] == nombre:
                return pais['id']
        return None
    
    def get_indice_por_nombre(self, nombre):
        for i, pais in enumerate(self.paises):
            if pais['Nombre'] == nombre:
                return i
        return 0
