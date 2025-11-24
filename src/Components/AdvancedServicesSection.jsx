import React from 'react';
import '../assets/style/Services.css';
import { 
  FaBrain, FaCube, FaVrCardboard, FaNetworkWired, FaLaptopCode, FaBullhorn, FaServer, 
  FaMicrosoft, FaPalette, FaMobileAlt, FaTools, FaUserShield, FaChartLine, FaArrowRight 
} from 'react-icons/fa';
import { Link } from 'react-router-dom';

const services = [
  { icon: <FaBrain />, title: "Artificial Intelligence", desc: "Data-driven AI solutions for modern businesses.", link: "/AI"},
  { icon: <FaCube />, title: "Blockchain Development", desc: "Decentralized apps & smart contracts.", link: "/Block"},
  { icon: <FaVrCardboard />, title: "AR & VR", desc: "Immersive 3D environments and simulations.", link: "/Ar"},
  { icon: <FaNetworkWired />, title: "IoT & APIs", desc: "Smart connectivity & seamless integration.", link:"/IoT"},
  { icon: <FaLaptopCode />, title: "Web Development", desc: "Fast, responsive, and secure websites.", link:'/Web'},
  { icon: <FaBullhorn />, title: "Branding & Marketing", desc: "Boost recognition & engage audience.", link:'/Brand'},
  { icon: <FaServer />, title: "DevOps Services", desc: "Efficient CI/CD pipelines.", link:"/DevOps"},
  { icon: <FaMicrosoft />, title: "Microsoft Solutions", desc: "Innovative business tools.", link:"/Micro"},
  { icon: <FaPalette />, title: "UI/UX Design", desc: "Beautiful, user-centric experiences.", link: "/UIUX"},
  { icon: <FaMobileAlt />, title: "Mobile Apps", desc: "Intuitive & high-performance apps.", link:"/mob"},
  { icon: <FaTools />, title: "Custom Software", desc: "Tailored development solutions.", link:"/Costom"},
  { icon: <FaUserShield />, title: "Cybersecurity", desc: "Protect assets & data securely.", link:"/cyber"},
  { icon: <FaChartLine />, title: "ERP Systems", desc: "Boost efficiency with ERP solutions.", link:"/ERP"},
];

function AdvancedServicesSection() {
  return (
    <section className="services-section">
      <div className="container">
        <div className="text-center mb-5">
          <h2 className="section-title">Custom Software Development Services</h2>
          <p className="section-subtitle">
            Empowering businesses to scale and transform with web, mobile, and software solutions.
          </p>
        </div>
        <div className="services-grid">
          {services.map((service, index) => (
            <div className="service-card" key={index}>
              <div className="icon-box1">{service.icon}</div>
              <h5>{service.title}</h5>
              <p>{service.desc}</p>
              <Link to={service.link} className="know-more">
                Know More <FaArrowRight />
              </Link>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default AdvancedServicesSection;
