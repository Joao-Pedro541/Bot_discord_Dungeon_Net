import discord
from discord.ext import commands

import random
import operator

intents = discord.Intents.all()
bot = commands.Bot("&", intents = intents)
token = input("insira o token do bot\n")
@bot.event
async def on_ready():
    print("iniciando resenha")
     
@bot.command()
async def roll(ctx,quant:int = 20,much:int = 1, *args):
    result = []
    op = []
    operacoes = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.truediv
    }
    
    for pos,i in enumerate(args):
        if pos + 1 >= len(args) or args[pos + 1] is None:
            continue

        if i in operacoes.keys():
            op.append((i,int(args[pos + 1]) ))
            
    for i in range(0,much):
        result.append(random.randint(1,int(quant)))
        
    
    mensagem = ""
    
    if op == []:
        mensagem = f"resultado: {much}d{quant}\n total:{result}"
    else:
        mq = f"".join(f"{i} {op[min(pos,len(op) - 1)][0]} {op[min(pos,len(op) - 1)][1]}, " for pos,i in enumerate(result))
        total = f"".join(f"{operacoes[op[min(pos,len(op) - 1)][0]](i,op[min(pos,len(op) - 1)][1])}, " for pos,i in enumerate(result))
        #operacoes[op[min(pos,len(op) - 1)][0]]
        mensagem = f"resultado: {much}d{quant} ({mq})\n total:({total})"

    await ctx.reply(mensagem)
    
bot.run(token)