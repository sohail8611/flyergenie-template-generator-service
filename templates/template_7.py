

TEMPLATE_7 = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>FlyGenie</title>

    <!-- Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap"
      rel="stylesheet"
    />

    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
  </head>

  <body class="h-screen grid place-items-center bg-white font-[Poppins,sans-serif]">
    <div class="w-[1275px] aspect-[1275/1650] relative overflow-hidden" id="wrapper">
      <!-- Main stays fixed at design size -->
      <main class="relative bg-white shadow-xl overflow-hidden w-[1275px] h-[1650px] origin-top-left" id="design">

        <!-- Hero Section -->
        <div class="flex w-full h-[40%] relative">
          {% if coverImage %}
          <img src="{{ coverImage }}" alt="Property" class="w-full h-full object-cover"/>
          {% endif %}

          {% if cover_title %}
          <div
            class="absolute left-0 bottom-0 w-[60%] flex items-center pl-12 py-6 text-white font-extrabold text-7xl tracking-[0.05em] bg-[#1f3b87] [clip-path:polygon(0_0,85%_0,100%_100%,0%_100%)]"
          >
            {{ cover_title }}
          </div>
          {% endif %}

          <div class="absolute top-0 right-[8%] w-[20%] h-[40%] bg-[#535666] bg-opacity-70"></div>
        </div>

        <!-- Address + Price bar -->
        <div class="relative top-[1%] w-full h-[7%] overflow-hidden">
          <!-- Left black polygon -->
          <div class="absolute inset-0 bg-black [clip-path:polygon(0_0,35%_0,40%_100%,0%_100%)]"></div>

          <!-- White diagonal divider -->
          <div class="absolute inset-0 bg-white [clip-path:polygon(35%_0,37%_0,42%_100%,40%_100%)]"></div>

          {% if Address %}
          <!-- Right blue section for address -->
          <div class="absolute inset-0 flex items-center justify-center bg-[#1f3b87] [clip-path:polygon(37%_0,100%_0,100%_100%,42%_100%)]">
            <p class="text-white relative left-[20%] text-[26px]">{{ Address }}</p>
          </div>
          {% endif %}

          {% if price %}
          <!-- Centered price text -->
          <div class="absolute text-white text-center top-1/2 left-[18%] -translate-x-1/2 -translate-y-1/2 transform">
            <div class="text-[64px] font-extrabold leading-tight break-all">{{ price }}</div>
          </div>
          {% endif %}
        </div>

        <!-- Gallery row -->
        <div class="flex mt-[3%] gap-4 w-full h-[250px]">
          {% if subImage1 %}
          <div class="flex-1">
            <img src="{{ subImage1 }}" alt="Image 1" class="w-full h-full object-cover"/>
          </div>
          {% endif %}
          {% if subImage2 %}
          <div class="flex-1">
            <img src="{{ subImage2 }}" alt="Image 2" class="w-full h-full object-cover"/>
          </div>
          {% endif %}
          {% if subImage3 %}
          <div class="flex-1">
            <img src="{{ subImage3 }}" alt="Image 3" class="w-full h-full object-cover"/>
          </div>
          {% endif %}
        </div>

        <!-- Description & Features -->
        <div class="flex justify-center h-[19%] items-start mx-auto px-10 py-10 gap-2">
          {% if description %}
          <div class="{% if property_features %}flex-1 basis-[68%]{% else %}flex-1 basis-full{% endif %}">
            <h2 class="text-4xl font-extrabold text-black leading-tight mb-6">Description Title</h2>
            <p class="text-gray-800 text-[27px] leading-[1em] mb-4 tracking-wide">{{ description }}</p>
          </div>
          {% endif %}

          {% if property_features %}
          <div class="flex-1 basis-[32%]">
            <h2 class="text-4xl font-extrabold pl-[4%] text-black leading-tight tracking-wide mb-4">Bullet Features</h2>
            <div>
              <ul class="space-y-3 pl-[10%] list-disc marker:text-black marker:font-extrabold marker:text-3xl break-inside-avoid">
                {% for feature in property_features %}
                <li class="text-black font-normal text-2xl leading-tight tracking-wide">{{ feature }}</li>
                {% endfor %}
              </ul>
            </div>
          </div>
          {% endif %}
        </div>

        <!-- Company Info -->
        <div class="px-10 py-2">
          {% if company_name %}
          <h2 class="text-4xl font-bold text-[#23408f] mb-[1%] leading-tight tracking-[0.1em]">{{ company_name }}</h2>
          {% endif %}
          {% if fullname %}
          <h2 class="text-4xl font-extrabold text-[black] tracking-[0.1em]">{{ fullname }}</h2>
          {% endif %}
        </div>

        <!-- Bottom Section -->
        <div class="absolute bottom-0 left-0 w-full flex items-end">
          <!-- Left Black Bar -->
          <div class="bg-black mb-[2%] h-[140px] text-white flex items-start 
              {% if LicenseNo or phone %}justify-between{% else %}justify-start{% endif %}
              basis-[54%] px-12">

            {% if LicenseNo or phone %}
            <div class="mt-2">
              {% if LicenseNo %}
              <p class="text-2xl mb-[5%]">{{ LicenseNo }}</p>
              {% endif %}
              {% if phone %}
              <p class="text-3xl mt-4 font-extrabold">{{ phone }}</p>
              {% endif %}
            </div>
            {% endif %}

            {% if email %}
            <div class="self-center">
              <p class="text-3xl">{{ email }}</p>
            </div>
            {% endif %}
          </div>

          <!-- Left Gap -->
          <div class="w-[1%]"></div>

          <!-- Agent Photo -->
          {% if avatar %}
          <div class="h-[220px] overflow-hidden basis-[12%]">
            <img src="{{ avatar }}" alt="Real Estate Agent" class="w-full h-full object-cover" />
          </div>
          {% endif %}

          <!-- Right Gap -->
          <div class="w-[1%]"></div>

          <!-- Right Black Bar -->
          {% if website %}
          <div class="bg-black mb-[2%] h-[140px] text-white flex items-center justify-center flex-grow basis-[34%]">
            <p class="text-3xl">{{ website }}</p>
          </div>
          {% endif %}
        </div>

      </main>
    </div>

    <script>
      function scaleDesign() {
        const wrapper = document.getElementById("wrapper");
        const design = document.getElementById("design");
        if (!wrapper || !design) return;
        const scale = wrapper.offsetWidth / 1275;
        design.style.transform = `scale(${scale})`;
      }

      window.addEventListener("resize", scaleDesign);
      window.addEventListener("load", scaleDesign);
    </script>
  </body>
</html>"""
