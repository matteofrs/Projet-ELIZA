import { Plus, MessageSquare, Sparkles } from 'lucide-react';

export default function How_it_work() {
  return (
    <section id='How_it_work' className="flex flex-col items-center bg-white py-24">

      <div className="text-center mb-16 px-6">
        <h1 className="text-4xl font-bold text-black">
          Comment ça marche ?
        </h1>
        <h4 className="mt-4 text-lg text-gray-600">
          Trois étapes simples pour commencer votre aventure
        </h4>
      </div>

      <div className="flex flex-col md:flex-row gap-8 md:gap-12 px-4">

        <article className="relative flex flex-col items-center text-center max-w-sm p-8 rounded-2xl border border-white/ shadow-sm bg-neutral-primary-soft hover:shadow-xl transition duration-300">
            <div className="absolute -top-4 left-8 bg-gradient-to-br from-slate-800 to-slate-900 text-white px-4 py-1 rounded-full text-sm font-bold">
                01
            </div>
          <div className="flex items-center justify-center w-12 h-12 rounded-lg bg-linear-to-tr from-purple-400 to-indigo-500">
            <Plus className="w-5 h-5 text-white" />
          </div>
          <h3 className="mt-6 text-xl font-semibold text-black">
            Ajouter le bot
          </h3>
          <p className="mt-2 text-gray-600">
            Invitez TravelBot sur votre serveur Discord en un clic
          </p>
        </article>

        <article className="relative flex flex-col items-center text-center max-w-sm p-8 rounded-2xl border border-white/ shadow-sm bg-neutral-primary-soft hover:shadow-xl transition duration-300">
            <div className="absolute -top-4 left-8 bg-gradient-to-br from-slate-800 to-slate-900 text-white px-4 py-1 rounded-full text-sm font-bold">
                02
            </div>
          <div className="flex items-center justify-center w-12 h-12 rounded-lg bg-linear-to-tr from-purple-400 to-indigo-500">
            <MessageSquare className="w-5 h-5 text-white" />
          </div>
          <h3 className="mt-6 text-xl font-semibold text-black">
            Poser une question
          </h3>
          <p className="mt-2 text-gray-600">
            Demandez des recommandations ou choisissez votre destination
          </p>
        </article>

        <article className="relative flex flex-col items-center text-center max-w-sm p-8 rounded-2xl border border-white/ shadow-sm bg-neutral-primary-soft hover:shadow-xl transition duration-300">
            <div className="absolute -top-4 left-8 bg-gradient-to-br from-slate-800 to-slate-900 text-white px-4 py-1 rounded-full text-sm font-bold">
                03
            </div>
          <div className="flex items-center justify-center w-12 h-12 rounded-lg bg-linear-to-tr from-purple-400 to-indigo-500">
            <Sparkles className="w-5 h-5 text-white" />
          </div>
          <h3 className="mt-6 text-xl font-semibold text-black">
            Recevoir des recommandations
          </h3>
          <p className="mt-2 text-gray-600">
            Obtenez des suggestions personnalisées et intelligentes instantanément
          </p>
        </article>

      </div>
    </section>
  );
}