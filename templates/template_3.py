TEMPLATE_3 = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>FlyGenie</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap"
      rel="stylesheet"
    />
    <script src="https://cdn.tailwindcss.com"></script>
  </head>
<body class="min-h-screen grid place-items-center bg-white" style="font-family: 'Poppins', sans-serif;">
  
  <!-- Wrapper scales with screen width -->
  <div id="wrapper" class="w-full max-w-[1275px] aspect-[1275/1650] relative overflow-hidden">
    <!-- Main design (fixed base size) -->
    <main id="design" class="absolute top-0 left-0 w-[1275px] h-[1650px] bg-white shadow-xl origin-top-left">
        
        <!-- Hero Section -->
        <section class="hero-section relative w-full h-[40%] bg-[white] overflow-hidden group">
          {% if main_image %}
          <svg class="absolute top-0 right-0 w-[80%] h-full" viewBox="0 0 100 120" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <clipPath id="clip-shape">
                <path d="M 30,0 L 100,0 L 100,120 L 30,120 L 0,60 Z" />
              </clipPath>
            </defs>
            <image href="{{ main_image }}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" clip-path="url(#clip-shape)" />
          </svg>
          {% endif %}

          {% if property_price %}
          <!-- Price -->
          <div class="absolute right-0 bottom-0 w-[45%] h-[25%] bg-[#23408f] [clip-path:polygon(0_0,100%_0,100%_100%,14.3%_100%)]">
            <div class="absolute top-1/2 left-[55.7%] -translate-x-1/2 -translate-y-1/2 
                        text-white font-extrabold italic text-center px-2 
                        text-[clamp(4rem,6rem,4rem)] leading-tight break-words">
              {{ property_price }}
            </div>
          </div>
          {% endif %}

          {% if cover_title or property_address %}
          <!-- Cover Title -->
          <div class="absolute left-0 bottom-0 w-[60%] h-[80%]">
            <div class="absolute inset-0 bg-[#23408f]/80 [clip-path:polygon(0_0,61.4%_0,100%_100%,0_100%)]"></div>

            {% if cover_title %}
            <div class="absolute top-[15%] left-[37.2%] -translate-x-1/2 text-white font-bold tracking-[3px] leading-tight text-center font-sans w-[65%] z-20">
              <div class="text-[clamp(4rem,5rem,6rem)] break-words">
                {{ cover_title }}
              </div>
            </div>
            {% endif %}

            <!-- Black bottom bar -->
            <div class="absolute bottom-0 left-0 w-full h-[30%] bg-black [clip-path:polygon(0_0,0_100%,100%_100%,88.6%_0)] z-10"></div>

            {% if property_address %}
            <div class="absolute bottom-[11.5%] left-[47.1%] -translate-x-1/2 
                        text-white text-3xl tracking-[2px] font-[Poppins] 
                        break-words text-center w-[90%] z-30">
              {{ property_address }}
            </div>
            {% endif %}
          </div>
          {% endif %}
        </section>

        <!-- Description & Features -->
        {% if property_description or features %}
        <div class="flex justify-center h-[27%] items-start max-w-7xl mx-auto px-20 py-20 gap-12">
          {% if property_description %}
          <div class="flex-1 basis-2/3">
            <h2 class="text-4xl font-extrabold text-[#23408f] leading-tight mb-6">Description</h2>
            <p class="text-black text-[25px] leading-relaxed mb-4 tracking-wide">{{ property_description }}</p>
          </div>
          {% endif %}
          {% if features %}
          <div class="flex-1 basis-1/3">
            <h2 class="text-4xl font-extrabold text-[#23408f] leading-tight tracking-wide mb-6">Bullet Features</h2>
            <div>
              <ul class="space-y-3 pl-6 list-disc marker:text-black marker:font-extrabold marker:text-2xl break-inside-avoid">
                {% for feature in features %}
                <li class="flex items-start text-black text-2xl">
                  <span class="inline-block w-4 h-4 min-w-[1rem] min-h-[1rem] rounded-full bg-black mt-1.5 mr-3 flex-shrink-0"></span>
                  <span class="flex-1">{{ feature }}</span>
                </li>
                {% endfor %}
              </ul>
            </div>
          </div>
          {% endif %}
        </div>
        {% endif %}

        <!-- Property Images -->
        {% if sub_image_1 or sub_image_2 or sub_image_3 %}
        <div class="flex gap-2 w-full">
          {% if sub_image_1 %}
          <div class="flex-1 h-[250px]">
            <img src="{{ sub_image_1 }}" alt="Image 1" class="w-full h-full object-cover " />
          </div>
          {% endif %}
          {% if sub_image_2 %}
          <div class="flex-1 h-[250px]">
            <img src="{{ sub_image_2 }}" alt="Image 2" class="w-full h-full object-cover " />
          </div>
          {% endif %}
          {% if sub_image_3 %}
          <div class="flex-1 h-[250px]">
            <img src="{{ sub_image_3 }}" alt="Image 3" class="w-full h-full object-cover" />
          </div>
          {% endif %}
        </div>
        {% endif %}

        <!-- Footer -->
        <div class="flex w-[100%] mt-[6%] h-[15%] mb-0 gap-4">
          <div class="flex-1 relative w-full h-[400px]">
            {% if phone or contact_email or website_url %}
              <div class="absolute inset-0 bg-[#1f3b87] [clip-path:polygon(0_0,35%_0,65%_100%,0_100%)]"></div>
              <div class="absolute inset-0 bg-white [clip-path:polygon(35%_0,38%_0,68%_100%,65%_100%)]"></div>
              <div class="absolute inset-0 bg-black [clip-path:polygon(38%_0,100%_0,100%_100%,68%_100%)]"></div>

              <div class="absolute top-[30%] p-[20px] left-[17%] -translate-y-1/2 -translate-x-1/2 flex flex-col justify-center items-center text-white gap-2">
                {% if phone %}<div class="text-4xl font-extrabold">{{ phone }}</div>{% endif %}
                {% if contact_email %}<div class="text-3xl font-bold">{{ contact_email }}</div>{% endif %}
                {% if website_url %}<div class="text-3xl font-bold">{{ website_url }}</div>{% endif %}
              </div>
            {% endif %}

            <div class="absolute top-[30%] right-[25%] -translate-y-1/2 translate-x-1/2 flex flex-col items-center text-white gap-2">
              {% if agent_name %}<div class="text-5xl font-extrabold">{{ agent_name }}</div>{% endif %}
              {% if license_no %}<div class="text-2xl font-semibold">{{ license_no }}</div>{% endif %}
              {% if company_name %}<div class="text-5xl font-bold">{{ company_name }}</div>{% endif %}
            </div>
          </div>

          {% if profile_picture %}
          <figure class="w-[200px] mt-[-60px] h-[300px]">
            <img class="w-full h-full object-cover" src="{{ profile_picture }}" alt="Real Estate Agent" />
          </figure>
          {% endif %}

          <svg class="h-full" width="60" viewBox="0 0 60 350" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none">
            <rect width="60" height="350" fill="black" />
          </svg>
        </div>
      </main>
    </div>

    <script>
      function scaleDesign() {
        const wrapper = document.getElementById("wrapper");
        const design = document.getElementById("design");
        const scale = wrapper.offsetWidth / 1275;
        design.style.transform = `scale(${scale})`;
      }
      window.addEventListener("resize", scaleDesign);
      window.addEventListener("load", scaleDesign);
    </script>
  </body>
</html>"""