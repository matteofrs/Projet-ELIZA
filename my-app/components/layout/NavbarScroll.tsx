"use client";

import { useEffect, useState } from "react";

export default function Navbar() {
  const [active, setActive] = useState("accueil");
  const [show, setShow] = useState(true);
  const [lastScrollY, setLastScrollY] = useState(0);

  const sections = [
    { id: "accueil", label: "Accueil" },
    { id: "Why_use_it", label: "Pourquoi l'utiliser ?" },
    { id: "How_it_work", label: "Comment ça marche ?" },
    { id: "Use_case", label: "Cas d'usage" },
    { id: "Ready_to_transorm", label: "Téléchargement"}
  ];

  const scrollToSection = (id: string) => {
    const el = document.getElementById(id);
    if (!el) return;

    const yOffset = -80;
    const y = el.getBoundingClientRect().top + window.scrollY + yOffset;

    window.scrollTo({ top: y, behavior: "smooth" });
    setActive(id);
  };

  useEffect(() => {
    const handleScroll = () => {
      if (window.scrollY > lastScrollY) {
        setShow(false);
      } else {
        setShow(true);
      }
      setLastScrollY(window.scrollY);
    };

    window.addEventListener("scroll", handleScroll);
    return () => window.removeEventListener("scroll", handleScroll);
  }, [lastScrollY]);

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            setActive(entry.target.id);
          }
        });
      },
      {
        rootMargin: "-50% 0px -50% 0px",
      }
    );

    sections.forEach((section) => {
      const el = document.getElementById(section.id);
      if (el) observer.observe(el);
    });

    return () => observer.disconnect();
  }, []);

  return (
    <nav
      className={`fixed top-0 left-0 w-full z-50 px-6 py-4 flex items-center justify-center gap-4 bg-gray-900/70 backdrop-blur-md transition-transform duration-300 ${
        show ? "translate-y-0" : "-translate-y-full"
      }`}
    >
      {sections.map((section) => (
        <button
          key={section.id}
          onClick={() => scrollToSection(section.id)}
          className={`px-4 py-2 rounded text-sm font-medium transition ${
            active === section.id
              ? "bg-white text-gray-900"
              : "text-white hover:bg-white/10"
          }`}
        >
          {section.label}
        </button>
      ))}
    </nav>
  );
}