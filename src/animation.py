"""
Animation utilities.
"""

import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation


class AnimationManager:

    def __init__(

        self,

        result

    ):

        self.result = result

    def animate_position(

        self,

        filename="results/animations/position.gif"

    ):

        fig, ax = plt.subplots(

            figsize=(10, 3)

        )

        ax.set_xlim(

            self.result.position.min() - 0.5,

            self.result.position.max() + 0.5

        )

        ax.set_ylim(

            -1,

            1

        )

        ax.set_xlabel(

            "Position (m)"

        )

        ax.set_yticks([])

        ax.grid(True)

        point, = ax.plot(

            [],

            [],

            "o",

            markersize=12

        )

        def update(frame):

            point.set_data(

                [

                    self.result.position[frame]

                ],

                [

                    0

                ]

            )

            return point,

        animation = FuncAnimation(

            fig,

            update,

            frames=len(

                self.result.time

            ),

            interval=30,

            blit=True

        )

        animation.save(

            filename,

            writer="pillow"

        )

        plt.close()