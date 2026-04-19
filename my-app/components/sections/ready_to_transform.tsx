"use client";
import { Bot } from "lucide-react";
export default function ReadyToTransform() {
  return (


    <section id="Ready_to_transorm" className=" min-h-screen flex flex-col items-center bg-[url('/images/vogue-merry-soleil.png')] bg-center bg-cover py-24 ">
   <div className="relative bg-black/50 rounded-3xl lg:p-16 shadow-2xl">
        <div className="mx-auto flex items-center justify-center w-16 h-16 rounded-full bg-white/10">
        <Bot className="w-10 h-10 text-white" />
            </div>
            <br />
      <div className="text-center mb-16 px-6">
            
        <h1 className="text-4xl font-bold text-white">
            Prêt à transformer votre expérience de voyage ?
        </h1>
        <br />
        <h4 className="mt-4 text-lg text-white-600">
            Merry ne se contente pas de répondre à vos questions :<br /> il anticipe vos besoins, s'adapte à votre contexte et rend la découverte locale vraiment accessible.
        </h4>
        
      </div>
     <a href="https://discord.com/oauth2/authorize?client_id=1489257583179989194&permissions=68608&integration_type=0&scope=bot" target="_blank" rel="noopener noreferrer" className="block w-fit mx-auto rounded-xl bg-linear-to-tr from-purple-400 to-indigo-500 px-6 py-4 font-semibold text-white shadow-lg  hover:from-indigo-500 hover:to-purple-400 transition">
              Télécharger sur Discord
            </a>
        <br />
                
        <div className="justify-center flex items-center gap-2">
          <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse" />
          Installation en 30 secondes
        
        
          <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse" />
          Prise en main facile
        
        
          <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse" />
          Disponible 24/7
        
        
          <div className="w-2 h-2 bg-green-400 rounded-full animate-pulse" />
          Gratuit à utiliser
        </div>
    </div>
    
    </section>
    
  );
}