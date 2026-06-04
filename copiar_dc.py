import discord
import asyncio
from discord.ext import commands

async def copiar_servidor(token, servidor_origen_id, servidor_destino_id):
    """
    Copia la estructura de un servidor a otro
    """
    intents = discord.Intents.default()
    intents.message_content = True
    intents.guilds = True
    intents.members = True
    
    bot = commands.Bot(command_prefix='!', intents=intents)
    
    @bot.event
    async def on_ready():
        print(f'✓ Bot conectado como {bot.user}')
        
        try:
            # Obtener servidores
            servidor_origen = bot.get_guild(servidor_origen_id)
            servidor_destino = bot.get_guild(servidor_destino_id)
            
            if not servidor_origen:
                print(f"❌ No se encontró el servidor origen (ID: {servidor_origen_id})")
                await bot.close()
                return
            
            if not servidor_destino:
                print(f"❌ No se encontró el servidor destino (ID: {servidor_destino_id})")
                await bot.close()
                return
            
            print(f"\n📋 Iniciando copia de '{servidor_origen.name}' a '{servidor_destino.name}'")
            print("=" * 60)
            
            # PASO 1: Copiar roles
            print("\n[1/3] Copiando roles...")
            roles_mapeados = {}
            roles_creados = 0
            
            for role in servidor_origen.roles:
                if role.name == "@everyone":
                    roles_mapeados[role.id] = servidor_destino.default_role
                    continue
                
                try:
                    nuevo_rol = await servidor_destino.create_role(
                        name=role.name,
                        color=role.color,
                        permissions=role.permissions,
                        mentionable=role.mentionable,
                        hoist=role.hoist
                    )
                    roles_mapeados[role.id] = nuevo_rol
                    roles_creados += 1
                    print(f"  ✓ Rol: {nuevo_rol.name}")
                except Exception as e:
                    print(f"  ✗ Error en rol {role.name}: {e}")
            
            print(f"✅ Roles copiados: {roles_creados}")
            
            # PASO 2: Copiar categorías y canales
            print("\n[2/3] Copiando categorías y canales...")
            categorias_creadas = 0
            canales_creados = 0
            
            for categoria in servidor_origen.categories:
                try:
                    # Crear categoría
                    nueva_categoria = await servidor_destino.create_category(name=categoria.name)
                    categorias_creadas += 1
                    print(f"  ✓ Categoría: {nueva_categoria.name}")
                    
                    # Copiar canales de texto
                    for canal_text in categoria.text_channels:
                        try:
                            await servidor_destino.create_text_channel(
                                name=canal_text.name,
                                category=nueva_categoria,
                                topic=canal_text.topic,
                                slowmode_delay=canal_text.slowmode_delay
                            )
                            canales_creados += 1
                            print(f"    ├─ 📝 Canal: {canal_text.name}")
                        except Exception as e:
                            print(f"    ├─ ✗ Error: {e}")
                    
                    # Copiar canales de voz
                    for canal_voz in categoria.voice_channels:
                        try:
                            await servidor_destino.create_voice_channel(
                                name=canal_voz.name,
                                category=nueva_categoria,
                                bitrate=canal_voz.bitrate,
                                user_limit=canal_voz.user_limit
                            )
                            canales_creados += 1
                            print(f"    ├─ 🎤 Canal: {canal_voz.name}")
                        except Exception as e:
                            print(f"    ├─ ✗ Error: {e}")
                
                except Exception as e:
                    print(f"  ✗ Error en categoría {categoria.name}: {e}")
            
            # Copiar canales sin categoría
            print(f"\n  Sin categoría:")
            for canal_text in servidor_origen.text_channels:
                if canal_text.category is None:
                    try:
                        await servidor_destino.create_text_channel(
                            name=canal_text.name,
                            topic=canal_text.topic,
                            slowmode_delay=canal_text.slowmode_delay
                        )
                        canales_creados += 1
                        print(f"    ├─ 📝 Canal: {canal_text.name}")
                    except Exception as e:
                        print(f"    ├─ ✗ Error: {e}")
            
            for canal_voz in servidor_origen.voice_channels:
                if canal_voz.category is None:
                    try:
                        await servidor_destino.create_voice_channel(
                            name=canal_voz.name,
                            bitrate=canal_voz.bitrate,
                            user_limit=canal_voz.user_limit
                        )
                        canales_creados += 1
                        print(f"    ├─ 🎤 Canal: {canal_voz.name}")
                    except Exception as e:
                        print(f"    ├─ ✗ Error: {e}")
            
            print(f"\n✅ Categorías creadas: {categorias_creadas}")
            print(f"✅ Canales creados: {canales_creados}")
            
            # PASO 3: Resumen final
            print("\n" + "=" * 60)
            print("✅ ¡COPIA COMPLETADA CON ÉXITO!")
            print("=" * 60)
            print(f"📊 Resumen:")
            print(f"   • Roles: {roles_creados}")
            print(f"   • Categorías: {categorias_creadas}")
            print(f"   • Canales: {canales_creados}")
            print(f"\n✓ Tu servidor destino tiene la estructura copiada")
            
        except Exception as e:
            print(f"❌ Error general: {e}")
        
        finally:
            await bot.close()
    
    try:
        await bot.start(token)
    except discord.errors.LoginFailure:
        print("❌ Token inválido")
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    print("=" * 60)
    print("🤖 COPIAR SERVIDOR DE DISCORD")
    print("=" * 60)
    
    # Obtener token
    token = input("\n📌 Ingresa tu TOKEN de Discord: ").strip()
    if not token:
        print("❌ Token no puede estar vacío")
        return
    
    # Obtener ID servidor origen
    try:
        servidor_origen = int(input("\n📥 Ingresa el ID del servidor a COPIAR: ").strip())
    except ValueError:
        print("❌ El ID debe ser un número")
        return
    
    # Obtener ID servidor destino
    try:
        servidor_destino = int(input("\n📤 Ingresa el ID del servidor DESTINO: ").strip())
    except ValueError:
        print("❌ El ID debe ser un número")
        return
    
    print("\n⏳ Conectando al bot...")
    print("(Esto puede tomar unos segundos)\n")
    
    # Ejecutar
    asyncio.run(copiar_servidor(token, servidor_origen, servidor_destino))

if __name__ == "__main__":
    main()
