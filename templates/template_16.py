TEMPLATE_16 = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{{ company_name or "Ever Anderson Real Estate" }}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap"
      rel="stylesheet"
    />
    <script src="https://cdn.tailwindcss.com"></script>
  </head>
  <body class="min-h-screen grid place-items-center font-[Poppins,sans-serif] bg-white">

    <!-- Wrapper -->
    <div id="wrapper" class="w-full max-w-[1275px] aspect-[1275/1650] relative overflow-hidden">
      
      <!-- Main Container -->
      <main id="design" class="absolute top-0 left-0 w-[1275px] h-[1650px] overflow-hidden shadow-xl origin-top-left">
        
        <div class="flex h-[75%]">

          <!-- Left Content -->
          <div class="w-[50%] flex flex-col relative z-10">
            
            {% if property_address %}
            <div class="text-[#616161] mb-4 p-[2%]">
              <p class="text-4xl font-bold mb-2">Property Address</p>
              <p class="text-3xl font-normal w-[70%]">{{ property_address }}</p>
            </div>
            {% endif %}

            {% if cover_title or property_price %}
            <div class="mb-1 p-[2%]">
              {% if cover_title %}
              <h2 class="text-7xl font-bold tracking-wide mb-2 text-[#b3a491]">{{ cover_title }}</h2>
              {% endif %}
              {% if property_price %}
              <p class="text-7xl font-normal text-black">{{ property_price }}</p>
              {% endif %}
            </div>
            {% endif %}

            <!-- Left Polygon -->
            <div class="bg-[#363636] text-white h-[1000px] w-[870px] [clip-path:polygon(0_0,70%_0,100%_100%,0_100%)] overflow-hidden flex flex-col">

              <!-- Text Section -->
              {% if property_description %}
              <div class="h-[65%] p-6">
                <h3 class="text-4xl uppercase font-extrabold mb-4">Description Title</h3>
                <p class="w-[60%] text-3xl leading-relaxed">{{ property_description }}</p>
              </div>
              {% endif %}

              <!-- Image Section -->
              {% if sub_image_1 %}
              <div class="h-[35%]">
                <img
                  src="{{ sub_image_1 }}"
                  alt="Interior design"
                  class="w-full h-full object-cover rounded-t-lg shadow-md"
                />
              </div>
              {% endif %}
            </div>
          </div>

          <!-- Right Content -->
          <div class="w-[80%] h-[100%]">
            
            {% if company_name %}
            <h1 class="absolute text-4xl font-bold text-[#363636] drop-shadow-lg z-10 top-4 right-4">
              {{ company_name }}
            </h1>
            {% endif %}

            <!-- Right Polygon -->
            <div class="relative h-full">
              <div class="absolute top-0 left-0 w-full h-full [clip-path:polygon(22%_0,100%_0,100%_100%,43%_100%,0%_29%)]">
                
                {% if main_image and sub_image_2 %}
                  <!-- When both images exist -->
                  <div class="h-[73%]">
                    <img
                      src="{{ main_image }}"
                      alt="Main house exterior"
                      class="w-full h-full object-cover"
                    />
                  </div>
                  <div class="h-[27%]">
                    <img
                      src="{{ sub_image_2 }}"
                      alt="Luxury interior"
                      class="w-full h-full object-cover"
                    />
                  </div>
                {% elif main_image %}
                  <!-- When sub_image_2 is missing, use full height for cover -->
                  <div class="h-full">
                    <img
                      src="{{ main_image }}"
                      alt="Main house exterior"
                      class="w-full h-full object-cover"
                    />
                  </div>
                {% endif %}
              </div>
            </div>
          </div>
        </div>

        <!-- More Features Section -->
        {% if features %}
        <div class="h-[12%] bg-white text-black flex flex-col items-center justify-center px-8 text-center">
          <div>
            <h4 class="text-6xl text-black tracking-[0.1em] font-bold mb-6">MORE FEATURES</h4>
            <div class="flex text-[#363636] flex-wrap justify-center gap-x-6 gap-y-2 text-[29px] leading-relaxed">
              {% for feature in features %}
              <div class="flex items-center gap-3">
                <span class="inline-block w-3 h-3 bg-black rotate-45"></span>
                <span>{{ feature }}</span>
              </div>
              {% endfor %}
            </div>
          </div>
        </div>
        {% endif %}

        <!-- Footer Section -->
        <div class="h-[13%] bg-[#e8e3d6] relative">
          <div class="flex items-center gap-6 w-full px-8 pt-8">
            
            <!-- Agent Photo -->
            {% if profile_picture %}
            <div class="flex-shrink-0 -mt-20">
              <img
                src="{{ profile_picture }}"
                alt="Agent"
                class="w-44 h-44 object-cover "
              />
            </div>
            {% endif %}
            
            <!-- Agent Info -->
            {% if agent_name or license_no %}
            <div class="flex-grow">
              {% if agent_name %}
              <h5 class="text-5xl text-[#363636] mb-2">{{ agent_name }}</h5>
              {% endif %}
              {% if license_no %}
              <p class="text-3xl text-[#363636]">{{ license_no }}</p>
              {% endif %}
            </div>
            {% endif %}
            
            <!-- Contact Info -->
            {% if phone or contact_email %}
            <div class="text-right flex-shrink-0">
              {% if phone %}
              <p class="text-6xl text-[#363636]/80 mb-8">{{ phone }}</p>
              {% endif %}
              {% if contact_email %}
              <p class="text-3xl text-[#363636]/70">{{ contact_email }}</p>
              {% endif %}
              {% if website_url %}
              <p class="text-3xl text-[#363636]/70">{{ website_url }}</p>
              {% endif %}
            </div>
            {% endif %}
          </div>
        </div>

      </main>
    </div>

    <!-- Scaling Logic -->
    <script>
      function scaleDesign() {
        const wrapper = document.getElementById('wrapper');
        const main = document.getElementById('design');
        const scale = wrapper.offsetWidth / 1275;
        main.style.transform = `scale(${scale})`;
      }
      window.addEventListener('resize', scaleDesign);
      window.addEventListener('load', scaleDesign);
    </script>

  </body>
</html>"""