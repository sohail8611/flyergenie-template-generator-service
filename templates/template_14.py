TEMPLATE_14= """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{{ company_name if company_name else 'Real Estate Flyer' }}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap"
      rel="stylesheet"
    />
    <script src="https://cdn.tailwindcss.com"></script>
  </head>
  <body class="min-h-screen grid place-items-center bg-[#ffffff] font-[Poppins,sans-serif]">
    <!-- Wrapper -->
    <div id="wrapper" class="w-full max-w-[1275px] aspect-[1275/1650] relative overflow-hidden">
      <!-- Main Container -->
      <main id="design"
        class="absolute top-0 left-0 w-[1275px] h-[1650px] bg-[#f7f2e7] overflow-hidden shadow-xl origin-top-left">
        <div class="flex gap-4 h-full">
          <!-- Left Content -->
          <div class="w-[60%] p-[4%] space-y-8">
            {% if company_name %}
            <h1 class="text-5xl font-bold text-black mb-2">
              {{ company_name }}
            </h1>
            {% endif %}

            {% if property_address %}
            <div class="text-black space-y-4">
              <p class="text-4xl font-semibold">Property Address</p>
              <p class="text-4xl font-normal">{{ property_address }}</p>
            </div>
            {% endif %}

            <div class="mb-8">
              {% if cover_title %}
              <h2 class="font-bold text-black tracking-[0.1em] leading-none mb-2"
                  style="font-size: clamp(32px, 10vw, 100px);">
                {{ cover_title }}
              </h2>
              {% endif %}

              {% if property_price %}
              <p class="text-8xl font-normal text-black break-all">
                {{ property_price }}
              </p>
              {% endif %}
            </div>

            {% if property_description %}
            <div class="mb-8">
              <h3 class="text-4xl font-extrabold text-black mb-4">
                DESCRIPTION TITLE
              </h3>
              <p class="text-black/70 w-[85%] text-[32px] leading-relaxed">
                {{ property_description }}
              </p>
            </div>
            {% endif %}
          </div>

          <!-- Right Images -->
          <div class="w-[40%] h-full relative overflow-visible">
            {% if main_image %}
            <img src="{{ main_image }}" alt="Main house exterior"
              class="w-full h-[50%] object-cover rounded-lg shadow-md [clip-path:polygon(0_0,100%_0,100%_85%,50%_100%,0_85%)]" />
            {% endif %}

            {% set sub_images = [] %}
            {% if sub_image_1 %}{% set _ = sub_images.append(sub_image_1) %}{% endif %}
            {% if sub_image_2 %}{% set _ = sub_images.append(sub_image_2) %}{% endif %}
            {% if sub_image_3 %}{% set _ = sub_images.append(sub_image_3) %}{% endif %}

            {% set positions = [
              {"top": "49%", "left": "80%", "z": "30"},
              {"top": "58.5%", "left": "28%", "z": "20"},
              {"top": "75%", "left": "-28%", "z": "0"}
            ] %}

            {% for img in sub_images %}
              {% set pos = positions[loop.index0] %}
              <div class="absolute top-[{{ pos.top }}] left-[{{ pos.left }}] 
                          -translate-x-1/2 -translate-y-1/2 w-full h-full 
                          max-w-[420px] max-h-[480px] z-[{{ pos.z }}]">
                <div class="w-full h-full p-4 bg-white 
                            [clip-path:polygon(50%_0%,100%_25%,100%_75%,50%_100%,0%_75%,0%_25%)]">
                  <img src="{{ img }}" alt="Interior view"
                    class="w-full h-full object-cover shadow-lg 
                           [clip-path:polygon(50%_0%,100%_25%,100%_75%,50%_100%,0%_75%,0%_25%)]" />
                </div>
              </div>
            {% endfor %}
          </div>
        </div>

        <!-- Footer -->
        <div class="absolute bottom-0 left-0 w-[100%] h-[40%] flex">
          <!-- Left Features Section -->
          {% if features %}
          <div class="relative w-[55%] h-full bg-[#e3ded4]  
              [clip-path:polygon(0_0,100%_65%,100%_100%,0_100%)] 
              flex flex-col justify-end items-start p-8 z-20">
            <h3 class="text-4xl font-bold mb-6 text-[#000000]">MORE FEATURES</h3>
            <div class="flex flex-col gap-2 text-4xl text-[#000000]">
              {% for feature in features %}
              <div>{{ feature }}</div>
              {% endfor %}
            </div>
          </div>
          {% endif %}

          <!-- Right Agent Section -->
          <div class="w-[68%] bg-[#3a3a3a]
              flex flex-col justify-start items-end text-white text-right
              [clip-path:polygon(100%_0,100%_100%,0_100%,0_70%)]
              -ml-[10%] p-8 z-10">

            <div class="flex flex-col pt-[30px] relative top-[20px] items-end space-y-5">

              <div class="{% if profile_picture %}w-[30%] h-[30%]{% else %}min-h-[120px]{% endif %} overflow-hidden">
                {% if profile_picture %}
                <img src="{{ profile_picture }}" alt="{{ agent_name if agent_name else 'Agent' }}" class="w-full h-full object-cover" />
                {% endif %}
              </div>

              {% if agent_name %}
              <h4 class="text-6xl font-extrabold">{{ agent_name }}</h4>
              {% endif %}

              {% if license_no %}
              <p class="text-3xl">License Number: {{ license_no }}</p>
              {% endif %}

              {% if phone %}
              <p class="text-5xl font-normal">{{ phone }}</p>
              {% endif %}

              {% if contact_email %}
              <p class="text-4xl">{{ contact_email }}</p>
              {% endif %}

              {% if website_url %}
              <p class="text-4xl">{{ website_url }}</p>
              {% endif %}
            </div>
          </div>
        </div>
      </main>
    </div>
  </body>
</html>"""
