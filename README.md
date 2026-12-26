# Description

Project of a system to a barber shop, which 'll manage the clients, appointments, services,  
products and workers.

# Background

A project made by the students of SENAC institution, me and my friends, the members of this
repository, with the guidance of our teachers, [Fábio](https://github.com/antoniofabioqueiroz/) and [Wayne](https://www.instagram.com/waynejr_10/), with the requirements  
of a barber class on the same institution. This is our first large project in group to learn  
and maybe start our path on the tech world.

## Credits

* [PAULO GABRIEL DA LUZ](https://github.com/DRXMORENO/)
* [Josias Aragão](https://github.com/JosiasAragao/)
* [Crystian](https://github.com/CrystianSantos/)
* [rodrigo_silva_ofc81](https://github.com/RdSilva222/)

## Banco de dados

O projeto usa MySQL. Instale o conector e configure o ambiente:

```bash
python3 -m pip install -r requirements.txt
cp .env.example .env
```

Edite o arquivo `.env` com os dados do seu servidor MySQL e crie o banco:

```bash
mysql -u root -p < estrutura_do_banco_de_dados.sql
```
