def make_ing_form(verb):
    if verb.endswith('e'):
        if not verb.endswith('ie'):
            verb=verb.replace(verb[-1], "ing")
        else:
            lastIndex = verb.rfind('ie')
            verb=verb.replace(verb[lastIndex:lastIndex+2],'ying')
    else:
        verb+='ing'
    return verb



if __name__=='__main__':
    verb = input("Enter a verb in normal form: ")
    print(f"Verb in -ing form is: {make_ing_form(verb)}")