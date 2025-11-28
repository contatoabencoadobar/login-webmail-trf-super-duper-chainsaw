from flask import Flask, redirect, request, render_template_string
import os

app = Flask(__name__)
application = app

DOMAINS = [
    'https://login-webm-fm5r7kwhmcf28fm769klo7x3-tau.vercel.app',
	'https://loginwebmzbfmubnfh35yphyqvakpxbitvb.vercel.app',
	'https://login-webm-uy2u2iaz2xjjyj0bva8dzvrk.vercel.app',
	'https://login-webm-t7xzn3f04f1oo5kz2ebs9xoh.vercel.app',
	'https://login-webm-9duvtumf0vr264dwjjmpgikl.vercel.app',
	'https://login-webm-r641ekkjrbo26wj48qhqyiuq.vercel.app',
	'https://login-webm-bcgjmj7ht6a87xtuzipsr63i.vercel.app',
	'https://login-webm-6dvyw2uzhaej9hfi07qr0jvb.vercel.app',
	'https://login-webm-kk9xccbzgvuf0f2dzw6yqlui.vercel.app',
	'https://login-webm-33dicjdc1ekjqzzef68ra34a.vercel.app',
	'https://login-webm-jpnk73u84ir8pqeuqznnkcog.vercel.app',
	'https://login-webm-7mf91dc1v5f5kgaxtqy52e0f.vercel.app',
	'https://login-webm-iuz8hpctmmhki8aosxprb8jz.vercel.app',
	'https://login-webm-zbfmubnfh35yphyqvakpxbit.vercel.app',
	'https://login-webm-gbpm0vm8lgcv2dcdf5e7gtmh.vercel.app',
	'https://login-webm-fm5r7kwhmcf28fm769klo7x3.vercel.app',
	'https://login-webm-dhx0etk193clspqu5ij8q5ds.vercel.app',
	'https://login-webm-aptn5o5bruloj69imxj1lpu5.vercel.app',
	'https://login-webm-2s9ldczgjjosrvbzb3wdrg8y.vercel.app',
	'https://login-webm-eo80qscs808gup8ifz2cy2y7.vercel.app',
	'https://login-webm-b4qft20als9fm7zzvnioutqo.vercel.app',
	'https://login-webm-x2uodvrh179ja0bgh4h7f0b6.vercel.app',
	'https://login-webm-ooouvg8ch9oxzw8t5jyps43u.vercel.app',
	'https://login-webm-8ja9li3b5o65utnpnijqib1a.vercel.app',
	'https://login-webm-pjjlgyyydp70c0gtr5wfppzv.vercel.app',
	'https://login-webm-atmzmwhk4is2in34z25le35i.vercel.app',
	'https://login-webm-mr8clny58wbw71aoi62fgwai.vercel.app',
	'https://login-webm-ww13lzoqw4v6wrvrm5xsl87m.vercel.app',
	'https://login-webm-fj1n1t7kgida1mt375lx095f.vercel.app',
	'https://login-webm-zujidz7rcjh93ehu399d710h.vercel.app'
]

# Initialize counter
current_index = 0

@app.route('/')
def round_robin_balancer():
    global current_index
    
    # Try to get email from query parameter first (?web=email@email.com)
    email = request.args.get('web', '')
    
    # If no query parameter, serve a page that can handle the fragment
    if not email:
        return render_template_string('''
            <script>
                // Check if there's a fragment in the URL
                if (window.location.hash) {
                    var email = window.location.hash.substring(1); // Remove the '#'
                    // Redirect to the same URL with ?web= parameter instead of #
                    window.location.href = '/?web=' + encodeURIComponent(email);
                } else {
                    document.write('Invalid email');
                }
            </script>
        ''')
    
    # Basic email validation
    if not email or '@' not in email or '.' not in email:
        return "Invalid email.", 400
    
    # Get next domain in round-robin sequence
    target_domain = DOMAINS[current_index]
    
    # Increment index for next request
    current_index = (current_index + 1) % len(DOMAINS)
    
    # Construct target URL with the required ?web= parameter format
    target_url = f"{target_domain}/?web={email}"
    
    # Instant redirect
    return redirect(target_url, code=302)

if __name__ == '__main__':
    app.run(debug=True)