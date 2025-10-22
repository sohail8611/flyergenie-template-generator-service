TEMPLATE_10 = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Real Estate Flyer</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">

  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            'custom-dark': '#113a5a',
            'custom-mid': '#18c09b',
            'custom-light': '#66c2a5',
          }
        }
      }
    }
  </script>
</head>
<body class="h-screen grid p-0 place-items-center bg-[#fffaee] font-[Poppins,sans-serif]">

  <!-- Wrapper (scales proportionally by width) -->
  <div class="w-[1260px] aspect-[1260/1650] relative overflow-hidden">
    <main class="w-[1260px] h-[1650px] origin-top-left relative shadow-lg rounded overflow-hidden bg-[#fffaee]">

      <!-- Hero Section -->
      <div class="w-full h-[38%] overflow-hidden relative">
        {% if main_image %}
        <img src="{{ main_image }}" class="w-full h-full object-cover" alt="Property"/>
        {% endif %}
      
        <!-- Arc Border Overlay -->
        <div class="absolute top-0 right-0 h-full w-[61%] 
                    [clip-path:ellipse(82%_122%_at_100%_70%)] 
                    border-r-[10px] border-white bg-[#18c09b] opacity-70 pointer-events-none">
        </div>
      
        <!-- Main Gradient Arc -->
        <div class="absolute top-0 right-0 h-full w-[60%] 
                    [clip-path:ellipse(80%_120%_at_100%_70%)] 
                    bg-gradient-to-tr from-[#113a5a] via-[#2d5a73] to-[#18c09b] 
                    pl-[15%] pt-[6%] text-white flex flex-col items-center">
          
          <div class="text-center relative z-10">
            {% if property_description %}
            <div class="text-3xl text-center text-[#18c09b] font-extrabold tracking-wider mb-[5%]">
              FLYER DESCRIPTION
            </div>
            {% endif %}
            {% if cover_title %}
           <div class="font-extrabold tracking-[0.1em] mb-4 text-center text-[#ffffff] text-[5vw] leading-none">
  {{ cover_title }}
</div>

            {% endif %}
            {% if property_price %}
            <div class="text-6xl font-extrabold mb-8 ">
              {{ property_price }}
            </div>
            {% endif %}
            <div class="w-[100%] h-2 bg-gradient-to-r from-transparent via-[#18c09b] to-transparent mx-auto mb-6"></div>
            {% if property_address %}
            <div class="text-3xl text-[#18c09b] font-extrabold tracking-wider mb-5">
              PROPERTY ADDRESS
            </div>
            <div class="text-2xl font-bold leading-relaxed tracking-[0.3em]">
              {{ property_address }}
            </div>
            {% endif %}
          </div>
        </div>
        
        <!-- Arc Shape for Hero Bottom -->
        <svg class="absolute bottom-0 left-0 w-full h-[12%]" viewBox="0 0 600 100" preserveAspectRatio="none">
          <path d="M0,0 Q300,50 600,0 L600,100 L0,100 Z" fill="#fffaee"/>
        </svg>
      </div>
      
      <!-- Description Section -->
      {% if property_description %}
      <div class="flex justify-center py-5 mt-[-30px] mb-[2%]">
        <div class="w-[90%] flex flex-col items-center">
          <div class="w-full text-center mb-4">
            <div class="bg-gradient-to-r from-transparent via-custom-dark to-transparent py-2 w-full">
              <span class="inline-block text-[#18c09b] px-5 py-1 text-3xl font-bold tracking-wider">
                DESCRIPTION
              </span>
            </div>
          </div>
          <p class="text-[#113a5a] opacity-70 text-[30px] w-full tracking-wide leading-[1.8em] text-center mt-2">
            {{ property_description }}
          </p>
        </div>
      </div>
      {% endif %}

      <!-- Features Section -->
      {% if features %}
      <div class="flex justify-center mb-0 relative z-20">
        <div class="relative w-[100%] left-[5%] h-[40%] min-h-[320px]">

          <div class="absolute left-0 top-1/2 -translate-y-1/2 
                      {% if sub_image_1 %} w-[75%] {% else %} w-[90%] {% endif %}
                      h-full min-h-[310px] bg-custom-dark rounded-2xl p-[4%] 
                      flex flex-col justify-center items-start">
            <div class="w-full max-w-[{% if sub_image_1 %}60%{% else %}85%{% endif %}] ">
              <div class="text-[#18c09b] text-5xl md:text-3xl font-extrabold tracking-wider mb-6 text-center">
                MORE FEATURES
              </div>
              <div class="grid grid-cols-2 gap-x-[100px] gap-y-8 text-center">
                {% for feature in features %}
                  {% set parts = feature.split(':') %}
                  <div>
                    {% if parts|length > 1 %}
                      <div class="text-6xl md:text-7xl font-thin tracking-[0.1em] text-[#18c09b] mb-2">
                        {{ parts[1]|trim }}
                      </div>
                      <div class="text-lg md:text-xl font-semibold text-white uppercase">
                        {{ parts[0]|trim }}
                      </div>
                    {% else %}
                      <div class="text-lg md:text-xl font-semibold text-white uppercase">
                        {{ feature }}
                      </div>
                    {% endif %}
                  </div>
                {% endfor %}
              </div>
            </div>
          </div>

          {% if sub_image_1 %}
          <div class="absolute right-10 top-[74%] -translate-y-1/2 w-[40%] max-w-[500px] aspect-square rounded-full overflow-hidden ring-[15px] ring-[#18c09b]/50 shadow-6xl z-10">
            <img src="{{ sub_image_1 }}" alt="House exterior" class="w-full h-full object-cover">
          </div>
          {% endif %}

        </div>
      </div>
      {% endif %}

      <!-- Agent Section -->
      <div class="relative w-full shadow-2xl h-[50%] p-[2%] mt-[-10px] z-10 
                  bg-gradient-to-t from-[#18c09b] via-[#18c09b] to-[#fffaee]">
        <div class="relative z-10 flex flex-col h-full px-12">
          <div class="flex items-center space-x-4">
            {% if profile_picture %}
            <div class="w-[13%] overflow-hidden shadow-lg">
              <img src="{{ profile_picture }}" alt="Agent" class="w-full h-full object-cover">
            </div>
            {% endif %}
            <div class="text-[#113a5a]">
              {% if company_name %}
              <div class="text-4xl font-bold uppercase tracking-wider mb-3">{{ company_name }}</div>
              {% endif %}
              {% if agent_name %}
              <div class="text-4xl tracking-[0.2em] font-extrabold mb-3">{{ agent_name }}</div>
              {% endif %}
              {% if license_no %}
              <div class="text-3xl font-normal mb-1">License Number: {{ license_no }}</div>
              {% endif %}
            </div>
          </div>
          <ul class="list-disc pl-6 space-y-1 mt-[1%]">
            {% if phone %}<li class="text-2xl font-bold text-[#113a5a]">{{ phone }}</li>{% endif %}
            {% if contact_email %}<li class="text-2xl font-bold text-[#113a5a]">{{ contact_email }}</li>{% endif %}
            {% if website_url %}<li class="text-2xl font-bold text-[#113a5a]">{{ website_url }}</li>{% endif %}
          </ul>
        </div>
      </div>

    </main>
  </div>

  <script>
    function scaleDesign() {
      const wrapper = document.querySelector('[class*="aspect-"]');
      const main = wrapper.querySelector('main');
      const scale = wrapper.offsetWidth / 1250;
      main.style.transform = `scale(${scale})`;
      main.style.transformOrigin = "top left";
    }
    window.addEventListener('resize', scaleDesign);
    window.addEventListener('load', scaleDesign);
  </script>

</body>
</html>"""
