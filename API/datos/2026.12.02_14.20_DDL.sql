USE iei_n2_c2_api;

CREATE TABLE geos(
    id AUTO_INCREMENT,
    lat DECIMAL(10, 4) NOT NULL,
    lng DECIMAL(10, 4) NOT NULL,
    
    CONSTRAINT pk_geos PRIMARY KEY (id)
)COMMENT = 'tabla de geos de JSOMPLACEHOLDER'

CREATE TABLE addresses(
    id AUTO_INCREMENT,
    street VARCHAR(50) NOT NULL,
    suite VARCHAR(25) NOT NULL,
    city VARCHAR(100) NOT NULL,
    zipcode VARCHAR(15) NOT NULL,
    geo INTERGER NOT NULL,

    CONSTRAINT pk_addresses PRIMARY KEY (id)
    CONSTRAINT fk_addresses_geo FOREIGN KEY (geo) REFRENCES geos(id),
)COMMENT = 'tabla de addresses de JSOMPLACEHOLDER'


CREATE TABLE companies(
    id AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    catchphrase VARCHAR(255) NOT NULL,
    bs TEXT NOT NULL,
    
    CONSTRAINT pk_companies PRIMARY KEY (id)
)COMMENT = 'tabla de companies de JSOMPLACEHOLDER'

CREATE TABLE user(
    id AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    usename VARCHAR(25) NOT NULL,
    email VARCHAR(100) NOT NULL,
    address INTERGER NOT NULL,
    phone VARCHAR(15) NOT NULL,
    website VARCHAR(2048) NOT NULL,

    CONSTRAINT pk_user PRIMARY KEY (id)
)COMMENT = 'tabla de usuarios de JSOMPLACEHOLDER'



[
  {
    "id": 1,
    "nombre": "Leanne Graham",
    "username": "Bret",
    "correo electrónico": "Sincere@april.biz",
    "dirección": {
      "calle": "Kulas Light",
      "suite": "Apto. 556",
      "ciudad": "Gwenborough",
      "código postal": "92998-3874",
      "geo": {
        "lat": "-37.3159",
        "lng": "81.1496"
      }
    },
    "teléfono": "1-770-736-8031 x56442",
    "sitio web": "hildegard.org",
    "empresa": {
      "nombre": "Romaguera-Crona",
      "catchPhrase": "Red neuronal cliente-servidor multicapa",
      "bs": "aprovechar los mercados electrónicos en tiempo real"
    }
  },