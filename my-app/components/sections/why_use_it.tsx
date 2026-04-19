import { UserSearch, MapPinned, MessagesSquare, Clock } from 'lucide-react';

export default function Why_use_it() {
  return (
    <section id='Why_use_it' className="flex flex-col items-center bg-white/98 py-24">

      <div className="text-center mb-16 px-6">
        <h1 className="text-4xl font-bold text-black">
            Pourquoi l'utiliser ?
        </h1>
        <h4 className="mt-4 text-lg text-gray-600">
            Un assistant intelligent qui transforme votre façon de découvrir de nouveaux lieux
        </h4>
      </div>

      <div className="flex flex-col md:flex-row gap-8 md:gap-3 px-6">

        <article className="flex flex-col items-center text-center max-w-sm p-8 rounded-2xl border border-white/ bg-white hover:shadow-md transition duration-300">
          <div className="flex items-center justify-center w-12 h-12 rounded-lg bg-linear-to-tr from-purple-400 to-indigo-500">
            <UserSearch className="w-5 h-5 text-white" />
          </div>
          <h3 className="mt-6 text-xl font-semibold text-black">
            Recommandations personnalisées
          </h3>
          <p className="mt-2 text-gray-600">
            Des suggestions adaptées à vos goûts, votre budget et vos préférences de voyage.
          </p>
        </article>

        <article className="flex flex-col items-center text-center max-w-sm p-8 rounded-2xl border border-white/ bg-white hover:shadow-md transition duration-300">
          <div className="flex items-center justify-center w-12 h-12 rounded-lg bg-linear-to-tr from-purple-400 to-indigo-500">
            <MapPinned className="w-5 h-5 text-white" />
          </div>
          <h3 className="mt-6 text-xl font-semibold text-black">
            Idées de sorties et lieux
          </h3>
          <p className="mt-2 text-gray-600">
            Découvrez des attractions, monuments, quartiers et spots secrets à explorer.
          </p>
        </article>

        <article className="flex flex-col items-center text-center max-w-sm p-8 rounded-2xl border border-white/ bg-white hover:shadow-md transition duration-300">
          <div className="flex items-center justify-center w-12 h-12 rounded-lg bg-linear-to-tr from-purple-400 to-indigo-500">
            <MessagesSquare className="w-5 h-5 text-white" />
          </div>
          <h3 className="mt-6 text-xl font-semibold text-black">
            Réponses rapides dans Discord
          </h3>
          <p className="mt-2 text-gray-600">
            Posez vos questions directement là où vous discutez, sans changer d'application.
          </p>
        </article>

        <article className="flex flex-col items-center text-center max-w-sm p-8 rounded-2xl border border-white/ bg-white hover:shadow-md transition duration-300">
          <div className="flex items-center justify-center w-12 h-12 rounded-lg bg-linear-to-tr from-purple-400 to-indigo-500">
            <Clock className="w-5 h-5 text-white" />
          </div>
          <h3 className="mt-6 text-xl font-semibold text-black">
            Gain de temps
          </h3>
          <p className="mt-2 text-gray-600">
            Organisez votre visite en quelques secondes au lieu de passer des heures à chercher.
          </p>
        </article>

      </div>
    </section>
  );
}