"use client"
import { useState } from "react";
import { ReactTyped } from "react-typed";
import Navbar from "../layout/NavbarScroll";

export default function Landing_page() {
  const [showVideo, setShowVideo] = useState(false);
  return (

    <section id="accueil" className="min-h-screen flex items-center bg-[url('/images/vogue_merry.png')] bg-cover bg-center">
      <Navbar/>
      <div className="mx-auto flex w-full max-w-8xl items-center justify-between px-5 md:px-25 lg:px-50">
        
        {/* LEFT */}
        <div className="flex max-w-xl flex-col items-start text-left">
          
          {/* badges */}
          <div className="mb-6 flex gap-3">
            <span className="rounded-full border border-white/20 bg-white/10 px-4 py-2 text-sm text-white backdrop-blur-sm">
              Assistant touristique IA
            </span>
            <span className="rounded-full border border-white/20 bg-white/10 px-4 py-2 text-sm text-white backdrop-blur-sm">
              Disponible sur Discord
            </span>
          </div>

          {/* title */}
          <h1 className="font-extrabold leading-tight text-white text-[clamp(2.5rem,5vw,4.5rem)]">
            Votre guide touristique{" "}
            <span className="inline-block sm:min-w-[12ch] md:min-w-[9ch] lg:min-w-[12ch]">
              <ReactTyped
                strings={[
                  '<span class="bg-gradient-to-tr from-purple-400 to-indigo-500 bg-clip-text text-transparent">intelligent</span>',
                ]}
                typeSpeed={50}
                backSpeed={150}
                loop
                contentType="html"
              />
            </span>{" "}
            directement sur Discord
          </h1>

          {/* text */}
          <p className="mt-6 text-white/80 max-w-md">
            Découvrez des lieux, activités, restaurants, événements et itinéraires personnalisés...
          </p>

          {/* buttons */}
          <div className="mt-8 flex gap-4">
            <a href="https://discord.com/oauth2/authorize?client_id=1489257583179989194&permissions=68608&integration_type=0&scope=bot" target="_blank" rel="noopener noreferrer" className="rounded-xl bg-linear-to-tr from-purple-400 to-indigo-500 px-6 py-4 font-semibold text-white shadow-lg hover:from-indigo-500 hover:to-purple-500 transition">
              Télécharger sur Discord
            </a>
            <button
              onClick={() => setShowVideo(true)}
              className="rounded-xl border-2 border-white/30 px-6 py-4 text-white backdrop-blur-sm hover:bg-white/10 transition"
            >
              Voir la démo
            </button>
          </div>

          {/* small text */}
          <div className="mt-6 flex gap-6 text-sm text-white">
            <span className="rounded-full border border-white/20 bg-white/10 px-2 py-2 text-sm text-white backdrop-blur-sm">• Installation rapide</span>
            <span className="rounded-full border border-white/20 bg-white/10 px-2 py-2 text-sm text-white backdrop-blur-sm">• Intuitif</span>
            <span className="rounded-full border border-white/20 bg-white/10 px-2 py-2 text-sm text-white backdrop-blur-sm">• 24/7</span>
          </div>

        </div>

        {/* RIGHT */}
        <div className="relative hidden lg:flex flex-1 justify-center">

          {/* glow derrière */}
          <div className="absolute h-[300px] w-[300px] rounded-full bg-cyan-500/20 blur-3xl"></div>

          {/* 🔥 VIDEO */}
          {showVideo ? (
            <video
              controls
              autoPlay
              className="relative z-10 w-full max-w-xl rounded-2xl shadow-2xl"
            >
              <source src="/video/demo.mp4" type="video/mp4" />
            </video>
          ) : (
            <div className="text-white/60 text-center">
            </div>
          )}

        </div>

      </div>

    </section>
  );
}