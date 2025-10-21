import threading
import logging
import time


def printname(name):
    print("hello " + name + "\n")


def increment(x):
    x += 1
    print(x)


if __name__ == "__main___":
    formatO = "%(asitime)s : %(message)s"
    logging.basicConfig(format=formatO, level=logging.INFO, datefmt="%H %M %S")

logging.info("Main: strating befor creating threads")
name = "helen"
thread1 = threading.Thread(target=printname, args=(name,), daemon=True)
thread1.start()
print("I am the thread name", thread1.name)
print("I am the thread id:", thread1.ident)
print("i am in life", thread1.is_alive())
thread2 = threading.Thread(target=increment, args=(3,))

thread2.start()
logging.info("after creating thread: %s")
thread1.join()
thread2.join()
###############################################
if controlFase == 1 and bandera == 0:
    audio = "/home/adil/PycharmProjects/pythonProject2/alertvoice/testvivo.mp3"
    # objectVoice.save(audio)
    # reproducir el audio:
    frente = 0
    pygame_thread = threading.Thread(target=self.agentVoice,
                                     args=(audio,))
    pygame_thread.start()
    bandera = 2

____________________________________________

if (longitudDerecho <= 10 and longitudIzquierdo <= 10
        and self.testparpadeo is False):
    self.count = self.count + 1
    print("contar parpadeo:", self.testparpadeo)
    self.testparpadeo = True

elif (longitudIzquierdo > 10 and longitudIzquierdo > 10 and
      self.testparpadeo is True):
    self.testparpadeo = False
    print("contar parpadeo:", self.count)
    cv2.putText(frame, f'Parapdeos:{self.count}', (70, 200),
                cv2.FONT_HERSHEY_COMPLEX, 0.5,
                (255, 255, 255), 1)

    if self.count >= 3:
        cv2.putText(frame, 'Parapdeos:OK', (200, 200),
                    cv2.FONT_HERSHEY_COMPLEX, 0.5,
                    (255, 255, 255), 1)
