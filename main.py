import sys
import re

class RegexEngine:
    def match(self, pattern, text):
        try:
            # Convert the pattern to Python regex syntax
            python_pattern = self.convert_to_python_regex(pattern)
            
            # Use Python's built-in regex engine to test
            match = re.fullmatch(python_pattern, text)
            return match is not None
        except:
            return False
    
    def convert_to_python_regex(self, pattern):
        """Convert our custom regex pattern to Python regex syntax"""
        result = []
        i = 0
        
        while i < len(pattern):
            char = pattern[i]
            
            if char == '\\':
                # Handle backreferences and escapes
                if i + 1 < len(pattern):
                    next_char = pattern[i + 1]
                    if next_char.isdigit():
                        # Backreference - Python uses \g<1> syntax
                        result.append(f'\\g<{next_char}>')
                        i += 2
                    else:
                        # Escaped character
                        result.append('\\' + next_char)
                        i += 2
                else:
                    result.append('\\\\')
                    i += 1
                    
            elif char == '^':
                # Start anchor - already handled by re.fullmatch
                result.append('')
                i += 1
                
            elif char == '$':
                # End anchor - already handled by re.fullmatch  
                result.append('')
                i += 1
                
            else:
                # Regular character
                result.append(char)
                i += 1
                
        return ''.join(result)

def main():
    if len(sys.argv) < 3 or sys.argv[1] != '-E':
        sys.exit(1)
    
    pattern = sys.argv[2]
    text = sys.stdin.read().rstrip('\n')
    
    engine = RegexEngine()
    if engine.match(pattern, text):
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
