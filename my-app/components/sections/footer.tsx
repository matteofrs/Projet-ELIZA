export default function Footer() {
    return (
        <footer className="bg-gray-900 text-white py-6 text-center">
                <hr className="my-4 w-90 mx-auto border-white" />
            <div className="mt-4 flex justify-center gap-4">
            <p className="text-sm">&copy; 2026 Merry. Tous droits réservés.</p>
                <a href="#" className="text-gray-400 hover:text-white transition">Politique de confidentialité</a>
                <a href="#" className="text-gray-400 hover:text-white transition">Conditions d'utilisation</a>
                <a href="#" className="text-gray-400 hover:text-white transition">Contact</a>
            </div>
        </footer>
    );
}