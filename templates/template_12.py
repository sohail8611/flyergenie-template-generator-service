
TEMPLATE_12 = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>FlyGenie - Scalable</title>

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
<body  class="h-screen grid place-items-center bg-white font-[Poppins,sans-serif]">
 <div class="w-[1275px] aspect-[1275/1650]  relative overflow-hidden">
    <main class="relative bg-white shadow-xl overflow-hidden w-[1275px] h-[1650px] origin-top-left">
        {% if property_address or company_name %}
        <div
          class="flex h-[5%] justify-between items-center bg-[#263e5b]/80 font-medium text-white text-3xl px-10 py-4 absolute top-0 left-0 w-full z-10"
        >
          {% if property_address %}<span>{{ property_address }}</span>{% endif %}
          {% if company_name %}<span>{{ company_name }}</span>{% endif %}
        </div>
        {% endif %}

        <div class="relative w-full h-[40.5%]">
          {% if main_image %}
          <img src="{{ main_image }}" alt="Property" class="w-full h-full object-cover" />
          {% endif %}

          {% if cover_title or property_price %}
          <div
            class="absolute bottom-0 w-full left-0 bg-black bg-opacity-50 p-4 flex flex-col items-end text-right"
          >
            {% if cover_title %}
            <div class="text-white font-extrabold text-7xl tracking-[0.03em]">
              {{ cover_title }}
            </div>
            {% endif %}
            {% if property_price %}
            <div class="text-white font-extrabold text-7xl tracking-[0.07em]">
              {{ property_price }}
            </div>
            {% endif %}
          </div>
          {% endif %}
        </div>

        <div class="flex w-full h-[50%] gap-8 bg-[#8e9792] relative ">
          <div
            class="w-1/2 bg-[#e6e2d9] flex flex-col gap-12 -mt-[10%] p-0 rounded-tr-3xl rounded-br-3xl"
          >
            {% if property_description %}
            <div class="mt-[7%]">
              <h2
                class="bg-[#738996]/90 w-[90%] text-center text-white text-5xl font-extrabold px-0 py-3 rounded-r-full uppercase shadow-lg mb-6"
              >
                Description Title
              </h2>
              <div class="px-6">
                <p class="text-3xl font-normal leading-[1.4em] text-[#738996]">
                  {{ property_description }}
                </p>
              </div>
            </div>
            {% endif %}

            {% if features %}
           <div>
  <h2
    class="bg-[#738996]/90 w-[80%] text-center text-white text-5xl font-extrabold px-0 py-3 rounded-r-full uppercase shadow-lg mb-6"
  >
    More Features
  </h2>
  <div class="px-6">
    <ul class="list-disc list-inside text-4xl font-semibold tracking-[0.05em] text-[#738996] space-y-2 marker:text-[#738996] marker:font-extrabold marker:text-5xl">
      {% for feature in features %}
      <li>{{ feature }}</li>
      {% endfor %}
    </ul>
  </div>
</div>

            {% endif %}
          </div>

<div class="w-1/2 flex flex-col">
  <div class="h-[5%]"></div>

  {% if sub_image_1 and sub_image_2 %}
    <div class="h-[40%] mb-[5%]">
      <img src="{{ sub_image_1 }}" alt="Image 1" class="w-[95%] h-full object-cover" />
    </div>
    <div class="h-[40%]">
      <img src="{{ sub_image_2 }}" alt="Image 2" class="w-[95%] h-full object-cover" />
    </div>
  
  {% elif sub_image_1 %}
    <div class="h-[85%]">
      <img src="{{ sub_image_1 }}" alt="Image 1" class="w-[95%] h-full object-cover" />
    </div>
  
  {% elif sub_image_2 %}
    <div class="h-[85%]">
      <img src="{{ sub_image_2 }}" alt="Image 2" class="w-[95%] h-full object-cover" />
    </div>
  {% endif %}

  <div class="flex-1"></div>
</div>

        </div>
<footer
  class="absolute left-0 w-full bg-[#738996] px-10 flex items-end gap-6 relative min-h-[160px] h-[160px]"
>
  <div
    class="absolute -top-10 right-0 w-[30%] h-16 bg-[#738996]"
    style="border-radius: 30px 0 0 0; transform: translateX(25%);"
  ></div>

  {% if profile_picture %}
  <img src="{{ profile_picture }}" alt="Agent" class="w-32 h-32 mb-2 object-cover shadow-lg" />
  {% endif %}

  <div class="flex justify-between mb-2 items-end w-full text-[#263e5b]">
    <div class="flex flex-col justify-end h-full">
      {% if agent_name %}
        <h3 class="text-6xl text-white font-normal">{{ agent_name }}</h3>
      {% endif %}

      <div class="h-8 flex items-center">
        {% if license_no %}
          <p class="text-3xl text-white font-normal">
            License Number: {{ license_no }}
          </p>
        {% endif %}
      </div>
    </div>

    <div class="flex mb-2 flex-col justify-center text-right">
      {% if phone %}
        <p class="text-5xl text-white">{{ phone }}</p>
      {% endif %}
      {% if contact_email %}
        <p class="text-3xl text-white">{{ contact_email }}</p>
      {% endif %}
      {% if website_url %}
        <p class="text-3xl text-white">{{ website_url }}</p>
      {% endif %}
    </div>
  </div>
</footer>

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
