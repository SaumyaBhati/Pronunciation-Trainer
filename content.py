"""Curated lesson and exercise content. Existing IPA strings are preserved verbatim."""

INDIC_PHONETICS = {'v_w_merger': {'title': '1. /v/ vs /w/ — Fricative and approximant',
                'problem': 'Some speakers merge /v/ and /w/. They differ in place and manner of '
                           'articulation.',
                'words': {'vet': {'ipa': '/v ɛ́ tʰ/',
                                  'target': '/v/',
                                  'target_description': 'Voiced labiodental fricative',
                                  'place': 'Labiodental',
                                  'manner': 'Fricative',
                                  'voicing': 'Voiced',
                                  'tip': 'Place your upper teeth gently against your lower lip. Push air '
                                         'through the narrow gap while vibrating your vocal folds.',
                                  'airflow': 'Continuous airflow through a narrow gap between the upper '
                                             'teeth and lower lip.',
                                  'contrast': 'For /w/, round the lips; the upper teeth do not touch the '
                                              'lower lip.',
                                  'sentence': 'The vet examined our cat.'},
                          'wet': {'ipa': '/w ɛ́ tʰ/',
                                  'target': '/w/',
                                  'target_description': 'Voiced labial-velar approximant',
                                  'place': 'Labial-velar',
                                  'manner': 'Approximant',
                                  'voicing': 'Voiced',
                                  'tip': 'Round your lips as if beginning /u/. Raise the back of your tongue '
                                         'towards the soft palate, then glide into the vowel.',
                                  'airflow': 'Smooth airflow without a friction-producing constriction.',
                                  'contrast': 'Do not let your upper teeth touch your lower lip; that '
                                              'contact is characteristic of /v/.',
                                  'sentence': 'I got all wet in the rain.'},
                          'vine': {'ipa': '/v ɑ́j n/',
                                   'target': '/v/',
                                   'target_description': 'Voiced labiodental fricative',
                                   'place': 'Labiodental',
                                   'manner': 'Fricative',
                                   'voicing': 'Voiced',
                                   'tip': 'Touch your upper teeth lightly to your lower lip. Let air pass '
                                          'continuously while keeping your vocal folds vibrating.',
                                   'airflow': 'Continuous airflow through the narrow labiodental '
                                              'constriction.',
                                   'contrast': 'Keep the sound continuous; do not replace it with rounded '
                                               '/w/.',
                                   'sentence': 'They picked the grapes off the vine.'},
                          'wine': {'ipa': '/w ɑ́j n/',
                                   'target': '/w/',
                                   'target_description': 'Voiced labial-velar approximant',
                                   'place': 'Labial-velar',
                                   'manner': 'Approximant',
                                   'voicing': 'Voiced',
                                   'tip': 'Round your lips and raise the back of your tongue towards the '
                                          'soft palate. Glide smoothly into the vowel.',
                                   'airflow': 'Smooth airflow without frication.',
                                   'contrast': 'Your upper teeth should not touch your lower lip.',
                                   'sentence': 'Wine is usually stronger than beer.'},
                          'vowel': {'ipa': '/v áw ə l/',
                                    'target': '/v/',
                                    'target_description': 'Voiced labiodental fricative',
                                    'place': 'Labiodental',
                                    'manner': 'Fricative',
                                    'voicing': 'Voiced',
                                    'tip': 'Place the upper teeth gently against the lower lip. Maintain '
                                           'friction and voicing as you begin the word.',
                                    'airflow': 'Continuous airflow through a narrow gap.',
                                    'contrast': 'Avoid rounding the lips as you would for /w/.',
                                    'sentence': 'English has several vowel sounds.'},
                          'wave': {'ipa': '/w ɛ́j v/',
                                   'target': '/w/',
                                   'target_description': 'Voiced labial-velar approximant',
                                   'place': 'Labial-velar',
                                   'manner': 'Approximant',
                                   'voicing': 'Voiced',
                                   'tip': 'Begin with rounded lips and a raised tongue dorsum. Glide into '
                                          'the vowel; do not touch your lower lip with your upper teeth.',
                                   'airflow': 'Smooth airflow with no friction at the start.',
                                   'contrast': 'The final /v/ is a separate labiodental fricative: upper '
                                               'teeth meet lower lip.',
                                   'sentence': 'A wave ruined his sandcastle.'}}},
 'dental_fricatives': {'title': '2. /θ/ and /ð/ — Dental fricatives',
                       'problem': 'These sounds may be replaced by dental stops. English /θ/ and /ð/ require '
                                  'continuous airflow.',
                       'words': {'think': {'ipa': '/θ ɪ́ ŋ kʰ/',
                                           'target': '/θ/',
                                           'target_description': 'Voiceless dental fricative',
                                           'place': 'Dental (interdental)',
                                           'manner': 'Fricative',
                                           'voicing': 'Voiceless',
                                           'tip': 'Place the tongue tip lightly between or just behind the '
                                                  'front teeth. Push air through continuously without '
                                                  'voicing.',
                                           'airflow': 'Continuous, turbulent airflow at the tongue–teeth '
                                                      'constriction.',
                                           'contrast': 'Do not stop the airflow and release it as a burst, '
                                                       'as in /t̪ʰ/.',
                                           'sentence': 'I think we can solve this problem.'},
                                 'this': {'ipa': '/ð ɪ́ s/',
                                          'target': '/ð/',
                                          'target_description': 'Voiced dental fricative',
                                          'place': 'Dental (interdental)',
                                          'manner': 'Fricative',
                                          'voicing': 'Voiced',
                                          'tip': 'Use the same tongue position as /θ/, but vibrate your '
                                                 'vocal folds while air passes continuously.',
                                          'airflow': 'Continuous airflow through the dental constriction, '
                                                     'with voicing.',
                                          'contrast': '/ð/ is voiced; /θ/ is voiceless. Their tongue '
                                                      'positions are essentially the same.',
                                          'sentence': 'This is the core objective.'}}},
 'dʒ_z_ʒ_contrast': {'title': '3. Postalveolar Affricate /ʤ/ vs Alveolar Sibilant /z/ vs Palatoalveolar '
                              'Sibilant /ʒ/',
                     'problem': '/dʒ/ is an affricate, whereas /z/ and /ʒ/ are fricatives with different '
                                'tongue constriction locations.',
                     'words': {'page': {'ipa': '/pʰ ɛ́j ʤ/',
                                        'target': '/ʤ/',
                                        'target_description': 'Voiced postalveolar affricate',
                                        'place': 'Postalveolar',
                                        'manner': 'Affricate',
                                        'voicing': 'Voiced',
                                        'tip': 'Bring the tongue blade close to the area behind the alveolar '
                                               'ridge. Briefly stop airflow, then release it into friction.',
                                        'airflow': 'A complete closure followed by a short period of '
                                                   'frication.',
                                        'contrast': 'Unlike /ʒ/, /dʒ/ begins with a stop closure.',
                                        'sentence': 'The graph is on page eight.'},
                               'pays': {'ipa': '/pʰ ɛ́j z/',
                                        'target': '/z/',
                                        'target_description': 'Voiced alveolar sibilant fricative',
                                        'place': 'Alveolar',
                                        'manner': 'Fricative',
                                        'voicing': 'Voiced',
                                        'tip': 'Place the tongue close to the alveolar ridge, just behind '
                                               'the upper front teeth. Let air hiss through while your vocal '
                                               'folds vibrate.',
                                        'airflow': 'Continuous, focused airflow producing sibilant friction.',
                                        'contrast': '/z/ is articulated farther forward than /ʒ/.',
                                        'sentence': 'This job pays him well.'},
                               'pleasure': {'ipa': '/pʰ l ɛ́ ʒ ə/',
                                            'target': '/ʒ/',
                                            'target_description': 'Voiced postalveolar fricative',
                                            'place': 'Postalveolar',
                                            'manner': 'Fricative',
                                            'voicing': 'Voiced',
                                            'tip': 'Raise the tongue blade towards the area just behind the '
                                                   'alveolar ridge. Maintain a narrow gap and voice the '
                                                   'sound.',
                                            'airflow': 'Continuous airflow through a narrow postalveolar '
                                                       'constriction.',
                                            'contrast': '/ʒ/ has no initial stop closure; compare it with '
                                                        '/dʒ/.',
                                            'sentence': 'It was a pleasure to meet you.'}}},
 'schwa_stress': {'title': '4. Word stress and schwa /ə/',
                  'problem': 'English unstressed syllables are often reduced. Schwa is a short, central, '
                             'relaxed vowel.',
                  'words': {'about': {'ipa': '/ə b ɑ́w tʰ/',
                                      'target': '/ə/',
                                      'target_description': 'Mid-central schwa vowel',
                                      'place': 'Central',
                                      'manner': 'Vowel (mid, usually reduced)',
                                      'voicing': 'Voiced',
                                      'tip': 'Relax your tongue and jaw. Keep the tongue near the centre of '
                                             'the mouth and make this unstressed vowel short and weak.',
                                      'airflow': 'Air passes freely through the vocal tract; there is no '
                                                 'oral constriction.',
                                      'contrast': 'Do not give the first syllable the prominence of the '
                                                  'stressed second syllable.',
                                      'sentence': 'What is this project about?'},
                            'police': {'ipa': '/pʰ ə l ɪ́j s/',
                                       'target': '/ə/',
                                       'target_description': 'Mid-central schwa vowel',
                                       'place': 'Central',
                                       'manner': 'Vowel (mid, usually reduced)',
                                       'voicing': 'Voiced',
                                       'tip': 'Keep the first vowel relaxed and brief. The main stress falls '
                                              'on the second syllable, whose vowel is longer and clearer.',
                                       'airflow': 'Open vocal tract with no fricative constriction.',
                                       'contrast': 'Avoid pronouncing the first syllable as a full, strongly '
                                                   'stressed vowel.',
                                       'sentence': 'The police guided the traffic.'}}},
 'e_a_ɑ_vowel_quality': {'title': '5. Vowel Quality /ɛ/ vs /a/ vs /ɑ/',
                         'problem': 'Practise vowel height, frontness, backness and length. Vowel '
                                    'realisations vary across British accents.',
                         'words': {'dress': {'ipa': '/d r ɛ́ s/',
                                             'target': '/ɛ/',
                                             'target_description': 'Front mid-open unrounded vowel (DRESS)',
                                             'place': 'Front',
                                             'manner': 'Vowel (mid-open)',
                                             'voicing': 'Voiced',
                                             'tip': 'Keep the tongue towards the front, with the jaw '
                                                    'moderately open. Keep the lips unrounded.',
                                             'airflow': 'Air passes freely; the tongue shapes the vowel '
                                                        'without friction.',
                                             'contrast': 'Keep this vowel relatively front; avoid moving it '
                                                         'towards a back vowel.',
                                             'sentence': 'She bought a new dress.'},
                                   'trap': {'ipa': '/tʰ r á pʰ/',
                                            'target': '/a/',
                                            'target_description': 'Near-open front unrounded vowel (TRAP)',
                                            'place': 'Front',
                                            'manner': 'Vowel (near-open)',
                                            'voicing': 'Voiced',
                                            'tip': 'Lower your jaw more than for the DRESS vowel while '
                                                   'keeping the tongue towards the front. Keep the lips '
                                                   'unrounded.',
                                            'airflow': 'Open vocal tract; no oral constriction.',
                                            'contrast': 'The jaw is more open than for the DRESS vowel.',
                                            'sentence': 'The animal fell into a trap.'},
                                   'palm': {'ipa': '/pʰ ɑ́ː m/',
                                            'target': '/ɑ/',
                                            'target_description': 'Long open back unrounded vowel (PALM)',
                                            'place': 'Back',
                                            'manner': 'Vowel (open, long)',
                                            'voicing': 'Voiced',
                                            'tip': 'Open your jaw and keep the tongue low and towards the '
                                                   'back. Keep the lips unrounded and sustain the vowel.',
                                            'airflow': 'Open vocal tract with no oral constriction.',
                                            'contrast': 'This is a long vowel; sustain it rather than making '
                                                        'it short.',
                                            'sentence': 'She rested her palm on the table.'}}}}
