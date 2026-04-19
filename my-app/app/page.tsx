import Landing_page from "@/components/sections/landing_page";
import How_it_work from "@/components/sections/How_it_work";
import Why_use_it from "@/components/sections/why_use_it";
import ReadyToTransform from "@/components/sections/ready_to_transform";
import Use_case from "@/components/sections/use_case";
import Footer from "@/components/sections/footer";



export default function Home() {
  return (
    <main>  
      <Landing_page />
      <Why_use_it />
      <How_it_work />
      <Use_case />
      <ReadyToTransform />
      <Footer />
    </main>
  );
}
